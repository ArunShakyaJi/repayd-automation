"""End-to-end RYSE payout test runner (order -> wait 10s -> approve -> wait 10s -> query 337).

Follows FlowMdFile/payout-testing-guide.md:
- Never modifies query 175 (GET only).
- Uses query 337 with SELECT-only SQL to inspect orderitempayouts and voucherpayouts.
- Prints every API response and highlights any missing tokens/fields.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import time
from decimal import Decimal as D, ROUND_HALF_UP
from pathlib import Path
from typing import Any

import requests

if str(Path(__file__).resolve().parent) not in sys.path:
    sys.path.insert(0, str(Path(__file__).resolve().parent))

from config_loader import load_config
from create_products import AUTH_TOKEN, ORGANISATION_ID, ORIGIN, USER_PK, build_headers
from order_vouchers import fetch_product_listing, lookup_or_create_customer, place_complimentary_order, place_order_for_voucher, post_step
from state_store import load_state
from watch_logs import BOLD, CYAN, GREEN, RED, YELLOW, ctext

MAGENTO_TOKEN = os.getenv("Magento_Auth_token") or os.getenv("MAGENTO_TOKEN", "")
AGGREGATE_TOKEN = os.getenv("AGGREGATE_TOKEN", AUTH_TOKEN)


def q(x: Any) -> D:
    return D(str(x)).quantize(D("0.01"), ROUND_HALF_UP)


def fetch_magento_order(origin: str, magento_token: str, increment_id: str) -> dict[str, Any]:
    """Fetch full order details (items, tax_percent, fees, shipping) from Magento REST API."""
    url = f"{origin}/rest/V1/orders"
    params = {
        "searchCriteria[filter_groups][0][filters][0][field]": "increment_id",
        "searchCriteria[filter_groups][0][filters][0][value]": increment_id,
        "searchCriteria[filter_groups][0][filters][0][conditionType]": "eq",
    }
    headers = {"Accept": "application/json", "Authorization": f"Bearer {magento_token}"}
    print(ctext(f"\n[Fetch Magento Order] GET {url} (increment_id={increment_id})", CYAN + BOLD))
    resp = requests.get(url, headers=headers, params=params, timeout=30)
    color = GREEN if resp.ok else RED
    print(ctext(f"HTTP {resp.status_code}", color + BOLD))
    data = resp.json()
    resp.raise_for_status()
    items = data.get("items", [])
    if not items:
        raise RuntimeError(f"No Magento order found for increment_id={increment_id}")
    return items[0]


def build_agg_headers(agg_token: str = AGGREGATE_TOKEN, org_id: int = ORGANISATION_ID) -> dict[str, str]:
    return {
        "accept": "application/json",
        "content-type": "application/json",
        "authorization": f"Bearer {agg_token}",
        "organisation": str(org_id),
    }


def fetch_orders(headers: dict[str, str], origin: str, org_id: int, user_pk: int) -> list[dict[str, Any]]:
    resp = post_step(
        headers,
        "Fetch Ryse Orders",
        "/api/v1/fetch_orders/",
        {"data": {"organisation_id": org_id, "page": 1, "page_size": 20, "user_pk": user_pk}},
        origin=origin,
    )
    return resp.get("results", [])


def approve_complimentary(
    headers: dict[str, str],
    origin: str,
    org_id: int,
    user_pk: int,
    reference_id: str,
    store_id: str = "960",
    comment: str = "Automated payout test approval",
) -> None:
    post_step(
        headers,
        "Get Complimentary Order Details",
        "/konect/v1/connectors/sync/Order_Details/",
        {
            "data": {
                "pk": reference_id,
                "id": reference_id,
                "reference_id": reference_id,
                "status": "Pending",
                "page": 1,
                "page_size": 10,
                "user_pk": user_pk,
            }
        },
        origin=origin,
    )
    post_step(
        headers,
        "Approve Complimentary Order",
        "/sl-api/process/webapi_handler/order-approved",
        {
            "data": {
                "reference_id": reference_id,
                "organisation_id": str(org_id),
                "item_store_id": str(store_id),
                "amount": "0",
                "decision": "approve",
                "comment": comment,
            }
        },
        origin=origin,
    )


def approve_offline_standard(
    headers: dict[str, str],
    origin: str,
    org_id: int,
    user_pk: int,
    order_row: dict[str, Any],
    bank_ref: str = "TEST-BANK-REF",
) -> None:
    ref_id = order_row["reference_id"]
    order_pk = order_row["pk"]
    amount_str = str(order_row.get("item_total", "0")).replace("SGD", "").replace("GBP", "").strip()
    try:
        amount_num: float | int = int(float(amount_str)) if float(amount_str).is_integer() else float(amount_str)
    except ValueError:
        amount_num = 100

    cust_amt_resp = post_step(
        headers,
        "Get Standard Order Details",
        "/konect/v1/connectors/sync/Customer_name_and_Amount/",
        {
            "data": {
                "pk": ref_id,
                "id": ref_id,
                "reference_id": ref_id,
                "status": order_row.get("status", "Pending Payment"),
                "order_status": order_row.get("order_status", "Pending Payment"),
                "order_type": order_row.get("order_type", "Standard"),
                "order_date": order_row.get("order_date", ""),
                "order_time": order_row.get("order_time", ""),
                "date_order": order_row.get("date_order"),
                "created_at": order_row.get("created_at", ""),
                "customer_name": order_row.get("customer_name", ""),
                "customer_email": order_row.get("customer_email", ""),
                "currency": order_row.get("currency", "SGD"),
                "order_gross": order_row.get("order_gross", ""),
                "item_total": order_row.get("item_total", ""),
                "item_tax": order_row.get("item_tax", ""),
                "tax": order_row.get("tax", 0),
                "shipment_fees": order_row.get("shipment_fees", ""),
                "shipment_tax": order_row.get("shipment_tax", ""),
                "service_charge": order_row.get("service_charge", ""),
                "total_tax": order_row.get("total_tax", ""),
                "payment_mode": order_row.get("payment_mode"),
                "invoice": order_row.get("invoice"),
                "user_pk": user_pk,
            }
        },
        origin=origin,
    )
    details_list = cust_amt_resp.get("results", []) if isinstance(cust_amt_resp, dict) else []
    details = details_list[0] if details_list and isinstance(details_list[0], dict) else {}
    approve_pk = details.get("pk", order_pk)
    approve_amount = details.get("amount_due", amount_num)
    approve_keys = details.get("keys", f"{order_row.get('currency', 'SGD')} {approve_amount}")
    approve_name = details.get("customer_name", order_row.get("customer_name", ""))

    post_step(
        headers,
        "Approve Standard Offline Payment",
        "/konect/v1/connectors/sync/approve-payment/",
        {
            "pk": approve_pk,
            "id": "",
            "reference_id": ref_id,
            "customer_name": approve_name,
            "payment_method": "Cheque/Check",
            "keys": approve_keys,
            "amount_due": approve_amount,
            "authentication_code": bank_ref,
            "date_of_payment": time.strftime("%Y-%m-%d"),
            "comments": "Automated offline payout test",
            "organisation_id": org_id,
            "user_pk": user_pk,
        },
        origin=origin,
    )


def run_select_337(agg_headers: dict[str, str], origin: str, org_id: int, sql: str, label: str) -> Any:
    """Save a SELECT-only query into 337 and execute it."""
    if not sql.lstrip().upper().startswith("SELECT"):
        raise ValueError("Rule 3 violation: Only SELECT statements are allowed in query 337.")

    put_url = f"{origin}/aggregate/v2/queries/337/"
    body = {
        "title": "Testing",
        "query": sql,
        "is_layout_present": False,
        "extra_data": {
            "filters": [
                {
                    "name": "is_active",
                    "type": "select",
                    "label": "Status",
                    "value": "true",
                    "options": [
                        {"label": "Active", "value": "true"},
                        {"label": "Inactive", "value": "false"},
                    ],
                    "labelKey": "label",
                    "valueKey": "value",
                }
            ],
            "columns": [{"id": "id", "Header": "Name", "disableSortBy": False}],
            "isTenant": True,
            "isCustomAPI": True,
        },
    }
    print(ctext(f"\n[Save Query 337 - {label}] PUT {put_url}", CYAN + BOLD))
    r_put = requests.put(put_url, headers=agg_headers, json=body, timeout=30)
    print(ctext(f"HTTP {r_put.status_code}", (GREEN if r_put.ok else RED) + BOLD))
    print(r_put.text[:500])
    r_put.raise_for_status()

    exec_url = f"{origin}/aggregate/v2/queries/execute/337/"
    print(ctext(f"\n[Execute Query 337 - {label}] POST {exec_url}", CYAN + BOLD))
    r_exec = requests.post(exec_url, headers=agg_headers, json={"data": {"organisation": org_id}}, timeout=30)
    color = GREEN if r_exec.ok else RED
    print(ctext(f"HTTP {r_exec.status_code}", color + BOLD))
    try:
        data = r_exec.json()
        print(ctext(json.dumps(data, indent=2), color))
    except ValueError:
        print(ctext(r_exec.text, color))
        data = r_exec.text
    return data


def verify_offline_monetary_voucher(
    ref_id: str,
    order_pk: Any,
    mg_items: list[dict[str, Any]],
    item_payout_rows: list[dict[str, Any]],
    voucher_payout_rows: list[dict[str, Any]],
) -> bool:
    """Compare offline monetary voucher DB rows against Section 8 expected values using Decimal."""
    all_pass = True
    print(ctext("\n=== Step 4: Automated Decimal Verification (Offline Monetary Voucher - TC-021) ===", BOLD + CYAN))

    if not item_payout_rows or not voucher_payout_rows:
        print(ctext("FAIL: Missing orderitempayouts or voucherpayouts rows.", RED + BOLD))
        return False

    row = item_payout_rows[0]
    vrow = voucher_payout_rows[0]
    mg = mg_items[0] if mg_items else {}

    base = q(mg.get("base_price", row.get("item_base_price", 0))) - q(mg.get("discount_amount", 0))
    tax_pct = q(mg.get("tax_percent", 0))
    exp_tax = q(base * tax_pct / D("100"))
    exp_ryse_fee = q(base * D("0.04"))
    exp_collected = D("0.00")
    exp_gateway = D("0.00")
    exp_payout = -exp_ryse_fee
    exp_treasury = D("0.00")

    checks = [
        ("orderitempayouts.item_base_price", exp_tax * 0 + base, q(row.get("item_base_price", 0))),
        ("orderitempayouts.item_tax", exp_tax, q(row.get("item_tax", 0))),
        ("orderitempayouts.received_by_ryse", exp_collected, q(row.get("received_by_ryse") or 0)),
        ("orderitempayouts.gateway_fee", exp_gateway, q(row.get("gateway_fee") or 0)),
        ("orderitempayouts.ryse_fee", exp_ryse_fee, q(row.get("ryse_fee", 0))),
        ("orderitempayouts.property_payout", exp_payout, q(row.get("property_payout", 0))),
        ("orderitempayouts.treasury_amount", exp_treasury, q(row.get("treasury_amount") or 0)),
        ("voucherpayouts.base_value", base, q(vrow.get("base_value", 0))),
        ("voucherpayouts.payout", exp_payout, q(vrow.get("payout", 0))),
        ("voucherpayouts.treasury_closing_balance", exp_treasury, q(vrow.get("treasury_closing_balance") or 0)),
        ("voucherpayouts.remaining_balance", base, q(vrow.get("remaining_balance", 0))),
    ]

    print(f"Case:        TC-021 (Offline Monetary / Open Value Voucher)")
    print(f"Order:       {ref_id} (orders_id={order_pk}), item {row.get('order_item_id')}, org {ORGANISATION_ID}")
    for field, exp_val, act_val in checks:
        ok = exp_val == act_val
        if not ok:
            all_pass = False
        status_str = ctext("PASS", GREEN + BOLD) if ok else ctext("FAIL", RED + BOLD)
        print(f"  [{status_str}] {field:42s} Expected={exp_val:>8} | Actual={act_val:>8}")

    overall = ctext("PASS", GREEN + BOLD) if all_pass else ctext("FAIL", RED + BOLD)
    print(f"Result:      {overall}")
    return all_pass


def fetch_latest_monetary_voucher(
    agg_headers: dict[str, str], origin: str, org_id: int, min_balance: int | float = 50
) -> dict[str, Any]:
    """Fetch the latest active Monetary Voucher with remaining_balance >= min_balance via Query 337."""
    sql = (
        f"SELECT id, voucher_id, voucher_code, orders_id, order_item_id, base_value, "
        f"remaining_balance, treasury_closing_balance, payment_mode "
        f"FROM voucherpayouts "
        f"WHERE organisation_id = {org_id} AND txn_type IN ('Voucher Issued', 'Comp Voucher Issued') "
        f"AND remaining_balance >= {min_balance} "
        f"ORDER BY created_at DESC LIMIT 5;"
    )
    res = run_select_337(agg_headers, origin, org_id, sql, "find source voucher")
    rows = res.get("results", []) if isinstance(res, dict) else []
    if not rows:
        raise RuntimeError("No active voucher with remaining_balance >= 50 found in voucherpayouts.")
    return rows[0]


def place_voucher_plus_offline_order(
    headers: dict[str, str],
    *,
    origin: str,
    domain: str,
    customer_id: int,
    customer_first_name: str,
    customer_last_name: str,
    customer_email: str,
    sku: str,
    price: int | float,
    voucher_code: str,
    voucher_amount: int | float,
) -> dict[str, Any]:
    """Place an order paid partly by voucher + remaining balance offline ('cash')."""
    full_name = f"{customer_first_name} {customer_last_name}".strip()

    cart_cust = post_step(
        headers,
        "Cart Customer Init (voucher+cash)",
        "/konect/v1/connectors/sync/Cart_create_customer_details/",
        {"organisation": None, "customer_id": customer_id, "is_complimentary": False, "domain": domain},
        origin=origin,
    )
    cart_new = post_step(
        headers,
        "Cart Create New (voucher+cash)",
        "/konect/v1/connectors/sync/Cart_create_new/",
        {"organisation": None, "customer_id": customer_id, "is_complimentary": False, "domain": domain},
        origin=origin,
    )
    cart_id = cart_new.get("cart_id") or cart_cust.get("cart_id") or 0

    from order_vouchers import build_cart_items_payload

    cart_items_payload = build_cart_items_payload(
        cart_id=cart_id,
        sku=sku,
        full_name=full_name,
        first_name=customer_first_name,
        last_name=customer_last_name,
        email=customer_email,
        domain=domain,
    )
    post_step(headers, "Add Item & Recipient (voucher+cash)", "/konect/v1/connectors/sync/update-recpient-details/", cart_items_payload, origin=origin)
    post_step(headers, "Confirm Customer & Billing (voucher+cash)", "/konect/v1/connectors/sync/add-customer-details-copy/", cart_items_payload, origin=origin)
    totals = post_step(
        headers,
        "Get Cart Total (before voucher)",
        "/konect/v1/connectors/sync/get-cart-total/",
        {
            "cart_id": cart_id,
            "customer_name": full_name,
            "customer_email": customer_email,
            "customer_first_name": customer_first_name,
            "customer_last_name": customer_last_name,
            "domain": domain,
        },
        origin=origin,
    )
    subtotal = totals.get("subtotal") or price
    grand_total = totals.get("grand_total") or price

    coupon_res = post_step(
        headers,
        "Coupon Get",
        "/konect/v1/connectors/sync/coupon-get/",
        {"coupon": voucher_code, "organisation": None, "domain": domain},
        origin=origin,
    )
    coupon_id = None
    if isinstance(coupon_res, dict):
        res_list = coupon_res.get("results") or []
        if isinstance(res_list, list) and res_list and isinstance(res_list[0], dict):
            coupon_id = res_list[0].get("coupon_id") or res_list[0].get("id") or res_list[0].get("pk")
        coupon_id = coupon_id or coupon_res.get("coupon_id") or coupon_res.get("id")

    post_step(
        headers,
        "Pre-submit Validation",
        "/konect/v1/connectors/sync/presubmit-validation-order/",
        {
            "voucher_code": voucher_code,
            "values": voucher_amount,
            "coupon_id": coupon_id,
            "voucher_amount": str(voucher_amount),
            "service_charge": "0",
            "domain": domain,
        },
        origin=origin,
    )

    apply_payload = {
        "payment_mode": "voucher",
        "total_amount": str(subtotal),
        "grand_total": str(grand_total),
        "subtotal": str(subtotal),
        "cart_id": cart_id,
        "organisation": None,
        "is_complimentary": False,
        "is_multiple_recipient": False,
        "customer_name": full_name,
        "customer_email": customer_email,
        "customer_first_name": customer_first_name,
        "customer_last_name": customer_last_name,
        "quote_id": str(cart_id),
        "customer_id": customer_id,
        "store_id": 1,
        "payment_method": "free",
        "coupon_code": None,
        "is_multi_recipient": True,
        "billing_address": cart_items_payload["billing_address"],
        "orders": [
            {
                "customer_id": None,
                "shipping_method": "customshipping_customshipping",
                "custom_data": {"gifting_note": "", "internal_note": "", "delivery_date": "", "delivery_time": "", "delivery_address": ""},
                "items": [
                    {
                        "sku": sku,
                        "qty": 1,
                        "gifting_note": "",
                        "internal_note": "",
                        "shipment": {
                            "shipping_method": "customshipping_customshipping",
                            "delivery_date": "",
                            "delivery_time": "",
                            "delivery_address": "",
                            "address_line_1": "",
                            "address_line_2": "",
                            "city": "",
                            "state": "",
                            "state_name": "",
                            "street": [],
                            "region_id": "",
                            "postal_code": "",
                            "country": "",
                            "country_id": "",
                            "country_name": "",
                            "company_name": "",
                            "recipient_name": full_name,
                            "recipient_email": customer_email,
                            "recipient_phone": "",
                            "gift_note": "",
                            "internal_note": "",
                        },
                        "recipient": {
                            "firstname": customer_first_name,
                            "lastname": customer_last_name,
                            "email": customer_email,
                            "telephone": "0000000000",
                            "company": "",
                            "street": [],
                            "city": "",
                            "region": "",
                            "region_id": "",
                            "postcode": "",
                            "country_id": "IN",
                        },
                    }
                ],
            }
        ],
        "service_charge": "0",
        "voucher_code": voucher_code,
        "coupon_id": coupon_id,
        "voucher_amount": str(voucher_amount),
        "domain": domain,
    }
    post_step(headers, "Apply Voucher", "/sl-api/process/webapi_handler/apply-voucher", apply_payload, origin=origin)

    totals_after = post_step(
        headers,
        "Get Cart Total (after voucher)",
        "/konect/v1/connectors/sync/get-cart-total/",
        {
            "cart_id": cart_id,
            "customer_name": full_name,
            "customer_email": customer_email,
            "customer_first_name": customer_first_name,
            "customer_last_name": customer_last_name,
            "domain": domain,
        },
        origin=origin,
    )
    rem_total = totals_after.get("grand_total")
    if rem_total is None:
        rem_total = max(0, float(grand_total) - float(voucher_amount))

    rem_mode = "voucher" if float(rem_total) <= 0 else "cash"
    return post_step(
        headers,
        f"Place Order ({rem_mode} remaining={rem_total})",
        "/konect/v1/connectors/sync/get-payment-new/",
        {
            "amount": str(rem_total),
            "cartId": cart_id,
            "cart_id": cart_id,
            "subtotal": str(subtotal),
            "coupon_id": coupon_id if rem_mode == "voucher" else None,
            "grand_total": str(rem_total),
            "orderPayload": [{"issue_type": "standard"}],
            "organisation": "",
            "payment_mode": rem_mode,
            "total_amount": str(subtotal),
            "voucher_code": voucher_code if rem_mode == "voucher" else None,
            "customer_name": full_name,
            "customer_email": customer_email,
            "voucher_amount": str(voucher_amount) if rem_mode == "voucher" else None,
            "is_complimentary": False,
            "complementary_code": "100 percent discount 572",
            "complimentary_reason": None,
            "domain": domain,
        },
        origin=origin,
    )


def main() -> int:
    cfg = load_config()
    cust = cfg["customer"]
    parser = argparse.ArgumentParser(description="Place, approve, wait 10s, and inspect payout DB rows via query 337.")
    parser.add_argument("--mode", choices=["complimentary", "cash", "voucher_cash"], default="complimentary")
    parser.add_argument("--sku", default="", help="Existing voucher/product SKU (defaults to latest in created_state.json)")
    parser.add_argument("--price", type=int, default=100)
    parser.add_argument("--voucher-amount", type=int, default=50, help="Amount to pay by voucher in voucher_cash mode")
    parser.add_argument("--reference-id", default="", help="Existing order reference_id to approve and inspect")
    args = parser.parse_args()

    headers = build_headers(origin=ORIGIN, org_id=ORGANISATION_ID, auth_token=AUTH_TOKEN)
    agg_headers = build_agg_headers(AGGREGATE_TOKEN, ORGANISATION_ID)
    state = load_state()

    sku = args.sku
    if not sku:
        if state["vouchers"]:
            sku = state["vouchers"][-1]["sku"]
        elif args.mode == "voucher_cash":
            src_voucher = fetch_latest_monetary_voucher(agg_headers, ORIGIN, ORGANISATION_ID, min_balance=args.voucher_amount)
            src_item_id = src_voucher.get("order_item_id")
            v_code = src_voucher["voucher_code"]
            matching_cust = next((c for c in state["customers"] if c.get("email") == cust["email"]), None)
            cid = matching_cust["customer_id"] if matching_cust else lookup_or_create_customer(
                headers, first_name=cust["first_name"], last_name=cust["last_name"], email=cust["email"], domain=cfg["domain"], origin=ORIGIN
            )
            place_voucher_plus_offline_order(
                headers,
                origin=ORIGIN,
                domain=cfg["domain"],
                customer_id=int(cid),
                customer_first_name=cust["first_name"],
                customer_last_name=cust["last_name"],
                customer_email=cust["email"],
                sku=sku,
                price=args.price,
                voucher_code=v_code,
                voucher_amount=args.voucher_amount,
            )
            target_ref = ""
        else:
            items = fetch_product_listing(headers, domain=cfg["domain"], origin=ORIGIN)
            sku = items[0]["sku"]

    if args.reference_id:
        target_ref = args.reference_id
        before_pks = set()
        print(ctext(f"=== Using existing order reference_id={target_ref} ===", BOLD + CYAN))
    else:
        print(ctext(f"=== Step 1: Placing {args.mode} order for SKU={sku} ===", BOLD + CYAN))
        before_orders = fetch_orders(headers, ORIGIN, ORGANISATION_ID, USER_PK)
        before_pks = {o.get("pk") for o in before_orders}

        if args.mode == "complimentary":
            order_resp = place_complimentary_order(
                headers,
                origin=ORIGIN,
                domain=cfg["domain"],
                customer_first_name=cust["first_name"],
                customer_last_name=cust["last_name"],
                customer_email=cust["email"],
                sku=sku,
                complimentary_reason="Payout automated test",
            )
            results = order_resp.get("results", [])
            target_ref = results[1] if len(results) > 1 else ""
        elif args.mode == "voucher_cash":
            src_voucher = fetch_latest_monetary_voucher(agg_headers, ORIGIN, ORGANISATION_ID, min_balance=args.voucher_amount)
            src_item_id = src_voucher.get("order_item_id")
            v_code = src_voucher["voucher_code"]
            matching_cust = next((c for c in state["customers"] if c.get("email") == cust["email"]), None)
            cid = matching_cust["customer_id"] if matching_cust else lookup_or_create_customer(
                headers, first_name=cust["first_name"], last_name=cust["last_name"], email=cust["email"], domain=cfg["domain"], origin=ORIGIN
            )
            place_voucher_plus_offline_order(
                headers,
                origin=ORIGIN,
                domain=cfg["domain"],
                customer_id=int(cid),
                customer_first_name=cust["first_name"],
                customer_last_name=cust["last_name"],
                customer_email=cust["email"],
                sku=sku,
                price=args.price,
                voucher_code=v_code,
                voucher_amount=args.voucher_amount,
            )
            target_ref = ""
        else:
            matching_cust = next((c for c in state["customers"] if c.get("email") == cust["email"]), None)
            cid = matching_cust["customer_id"] if matching_cust else lookup_or_create_customer(
                headers, first_name=cust["first_name"], last_name=cust["last_name"], email=cust["email"], domain=cfg["domain"], origin=ORIGIN
            )
            place_order_for_voucher(
                headers,
                origin=ORIGIN,
                domain=cfg["domain"],
                customer_id=int(cid),
                customer_first_name=cust["first_name"],
                customer_last_name=cust["last_name"],
                customer_email=cust["email"],
                sku=sku,
                price=args.price,
                payment_mode="cash",
            )
            target_ref = ""

        print(ctext("\nWaiting 10s for order to sync to Ryse...", YELLOW))
        time.sleep(10)

    matched = None
    for attempt in range(1, 5):
        after_orders = fetch_orders(headers, ORIGIN, ORGANISATION_ID, USER_PK)
        for row in after_orders:
            if target_ref and row.get("reference_id") == target_ref:
                matched = row
                break
            if not target_ref and row.get("pk") not in before_pks:
                matched = row
                break
        if matched:
            break
        if attempt < 4:
            print(ctext(f"Order not in fetch_orders yet (attempt {attempt}/4); waiting 5s...", YELLOW))
            time.sleep(5)

    if not matched:
        print(ctext("Error: New order did not appear in fetch_orders/ after 10s.", RED))
        return 1

    ref_id = matched["reference_id"]
    order_pk = matched["pk"]
    print(ctext(f"\n=== Step 2: Found synced order ref={ref_id}, pk={order_pk}; approving... ===", BOLD + CYAN))

    if args.mode == "complimentary":
        approve_complimentary(headers, ORIGIN, ORGANISATION_ID, USER_PK, ref_id)
    else:
        if matched.get("order_status") in ("Confirmed", "Processing", "Complete"):
            print(ctext(f"Order {ref_id} is already '{matched.get('order_status')}', skipping offline approval.", YELLOW))
        else:
            approve_offline_standard(headers, ORIGIN, ORGANISATION_ID, USER_PK, matched)

    print(ctext("\nWaiting 10s for payout calculation & DB write...", YELLOW))
    time.sleep(10)

    magento_items: list[dict[str, Any]] = []
    if MAGENTO_TOKEN:
        mg_order = fetch_magento_order(ORIGIN, MAGENTO_TOKEN, ref_id)
        magento_items = mg_order.get("items", [])
        for it in magento_items:
            ext = it.get("extension_attributes") or {}
            print(
                ctext(
                    f"  Magento Item id={it.get('item_id')} sku={it.get('sku')} "
                    f"base_price={it.get('base_price')} discount={it.get('discount_amount')} "
                    f"tax_percent={it.get('tax_percent')} tax_amount={it.get('tax_amount')} "
                    f"service_charge={ext.get('mageworx_fee_total')} "
                    f"service_tax={ext.get('mageworx_tax_amount')}",
                    CYAN,
                )
            )
    else:
        print(ctext("\n[Note] Magento_Auth_token not set in .env -> skipping GET /rest/V1/orders.", YELLOW))

    print(ctext(f"\n=== Step 3: Checking orderitempayouts & voucherpayouts for orders_id={order_pk} via Query 337 ===", BOLD + CYAN))
    sql_item_payouts = (
        f"SELECT * FROM orderitempayouts "
        f"WHERE organisation_id = {ORGANISATION_ID} AND orders_id = {order_pk} "
        f"ORDER BY created_at DESC;"
    )
    item_payout_res: Any = {}
    for attempt in range(1, 4):
        item_payout_res = run_select_337(agg_headers, ORIGIN, ORGANISATION_ID, sql_item_payouts, "orderitempayouts")
        if isinstance(item_payout_res, dict) and item_payout_res.get("results"):
            break
        if attempt < 3:
            print(ctext(f"No orderitempayouts row yet for orders_id={order_pk} (attempt {attempt}/3); waiting 10s...", YELLOW))
            time.sleep(10)

    sql_voucher_payouts = (
        f"SELECT * FROM voucherpayouts "
        f"WHERE organisation_id = {ORGANISATION_ID} AND orders_id = {order_pk} "
        f"ORDER BY created_at DESC;"
    )
    voucher_payout_res = run_select_337(agg_headers, ORIGIN, ORGANISATION_ID, sql_voucher_payouts, "voucherpayouts")

    if args.mode == "cash":
        item_rows = item_payout_res.get("results", []) if isinstance(item_payout_res, dict) else []
        voucher_rows = voucher_payout_res.get("results", []) if isinstance(voucher_payout_res, dict) else []
        passed = verify_offline_monetary_voucher(ref_id, order_pk, magento_items, item_rows, voucher_rows)
        return 0 if passed else 1
    elif args.mode == "voucher_cash":
        sql_redeem = (
            f"SELECT id, voucher_id, orders_id, order_item_id, redeem_order_id, txn_type, "
            f"base_value, redeemed_amount, payout, current_balance, remaining_balance, "
            f"treasury_opening_balance, treasury_credit, treasury_closing_balance, created_at "
            f"FROM voucherpayouts "
            f"WHERE organisation_id = {ORGANISATION_ID} AND redeem_order_id = {order_pk} "
            f"ORDER BY created_at DESC;"
        )
        run_select_337(agg_headers, ORIGIN, ORGANISATION_ID, sql_redeem, "voucherpayouts (redeemed)")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
