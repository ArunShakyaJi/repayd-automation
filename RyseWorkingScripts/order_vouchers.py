"""Create/select RYSE vouchers and place offline ('cash') and 'card' orders via APIs.

Flow (based on FlowMdFile/RYSE_Product_Module_Voucher_Creation.md):
1. Resolve customer_id via POST /sl-api/process/webapi_handler/customer-orderlist
   (or create via /konect/v1/connectors/sync/create-customer/ if not found).
2. Fetch product listing via POST /konect/v1/connectors/sync/product_get/ to select
   a voucher (or create fresh vouchers and verify them in product_get/).
3. Place offline ('cash') order and 'card' order using the exact cart payloads:
   Cart_create_customer_details -> Cart_create_new -> update-recpient-details ->
   add-customer-details-copy -> get-cart-total -> get-payment-new.
4. Persist all created/used records in RyseWorkingScripts/created_state.json.
"""

from __future__ import annotations

import argparse
import json
import os
import sys
import time
from pathlib import Path
from typing import Any

import requests

if str(Path(__file__).resolve().parent) not in sys.path:
    sys.path.insert(0, str(Path(__file__).resolve().parent))

from config_loader import load_config
from create_products import (
    AUTH_TOKEN,
    ORGANISATION_ID,
    ORIGIN,
    USER_PK,
    build_headers,
    create_product,
    fetch_categories,
    fetch_outlets,
    format_outlet,
    resolve_categories,
)
from create_vouchers import build_voucher_payload
from state_store import load_state, record_item
from watch_logs import BOLD, CYAN, GREEN, RED, YELLOW, ctext

DEFAULT_DOMAIN = os.getenv("RYSE_DOMAIN", "celloh2o")
API_TIMINGS: list[tuple[str, str, int, float]] = []


def post_step(
    headers: dict[str, str],
    step_name: str,
    path: str,
    payload: dict[str, Any],
    *,
    origin: str = ORIGIN,
    dry_run: bool = False,
) -> dict[str, Any]:
    """POST to an endpoint and print color-coded status, timing, & JSON response."""
    url = f"{origin}{path}"
    print(ctext(f"\n[{step_name}] POST {url}", CYAN + BOLD))
    if dry_run:
        print(json.dumps(payload, indent=2))
        return {}

    req_headers = dict(headers)
    req_headers.setdefault("organisation", str(ORGANISATION_ID))
    t0 = time.perf_counter()
    resp = requests.post(url, headers=req_headers, json=payload, timeout=30)
    elapsed = time.perf_counter() - t0
    API_TIMINGS.append((step_name, path, resp.status_code, elapsed))

    color = GREEN if 200 <= resp.status_code < 300 else RED
    print(ctext(f"HTTP {resp.status_code} ({elapsed:.3f}s)", color + BOLD))
    try:
        data = resp.json()
        print(ctext(json.dumps(data, indent=2), color))
    except ValueError:
        print(ctext(resp.text, color))
        data = {"raw": resp.text}
    resp.raise_for_status()
    return data if isinstance(data, dict) else {"data": data}


def _extract_value(data: Any, *keys: str) -> Any:
    """Recursively search dict/list responses for the first non-None matching key."""
    if isinstance(data, dict):
        for key in keys:
            if data.get(key) is not None:
                return data[key]
        for v in data.values():
            found = _extract_value(v, *keys)
            if found is not None:
                return found
    elif isinstance(data, list):
        for item in data:
            found = _extract_value(item, *keys)
            if found is not None:
                return found
    return None


def lookup_or_create_customer(
    headers: dict[str, str],
    *,
    first_name: str,
    last_name: str,
    email: str,
    domain: str,
    origin: str = ORIGIN,
    dry_run: bool = False,
) -> int:
    """Look up customer_id via customer-orderlist; create via create-customer if missing."""
    lookup_resp = post_step(
        headers,
        "Lookup Customer",
        "/sl-api/process/webapi_handler/customer-orderlist",
        {
            "data": {"page_size": 20, "page": 1, "user_pk": None, "search": email},
            "domain": domain,
        },
        origin=origin,
        dry_run=dry_run,
    )
    if dry_run:
        return 0

    cid = _extract_value(lookup_resp, "customer_id", "id", "pk")
    if cid is not None:
        record_item("customers", {"customer_id": int(cid), "email": email, "domain": domain, "origin": origin})
        return int(cid)

    print(ctext(f"Customer '{email}' not found in listing; creating...", YELLOW))
    create_resp = post_step(
        headers,
        "Create Customer",
        "/konect/v1/connectors/sync/create-customer/",
        {
            "pk": "",
            "first_name": first_name,
            "last_name": last_name,
            "email": email,
            "phone_number": None,
            "search": {},
            "organisation_id": None,
            "user_pk": None,
            "domain": domain,
        },
        origin=origin,
        dry_run=dry_run,
    )
    cid = _extract_value(create_resp, "customer_id", "id", "pk")
    if cid is None:
        raise RuntimeError(f"Could not resolve customer_id from response: {create_resp}")
    record_item("customers", {"customer_id": int(cid), "email": email, "domain": domain, "origin": origin})
    return int(cid)


def fetch_product_listing(
    headers: dict[str, str],
    *,
    domain: str,
    origin: str = ORIGIN,
    dry_run: bool = False,
) -> list[dict[str, Any]]:
    """Fetch product/voucher listing via POST /konect/v1/connectors/sync/product_get/."""
    resp = post_step(
        headers,
        "Get Product Listing",
        "/konect/v1/connectors/sync/product_get/",
        {"page": 1, "page_size": 20, "domain": domain},
        origin=origin,
        dry_run=dry_run,
    )
    if dry_run:
        return []
    for key in ("results", "items", "data"):
        val = resp.get(key)
        if isinstance(val, list):
            return [x for x in val if isinstance(x, dict)]
    return []


def build_cart_items_payload(
    *,
    cart_id: Any,
    sku: str,
    full_name: str,
    first_name: str,
    last_name: str,
    email: str,
    domain: str,
    is_complimentary: bool = False,
) -> dict[str, Any]:
    """Build the shared cartItems + billing_address payload for order/recipient endpoints."""
    return {
        "cart_id": cart_id,
        "is_complimentary": is_complimentary,
        "customer_name": full_name,
        "customer_email": email,
        "customer_first_name": first_name,
        "customer_last_name": last_name,
        "cartItems": {
            "groups": [
                {
                    "shipment_type": "digital_delivery",
                    "items": [
                        {
                            "item_id": None,
                            "sku": sku,
                            "qty": 1,
                            "item_gifting_note": "",
                            "item_comment": "",
                            "virtual_name": full_name,
                            "virtual_email": email,
                            "virtual_phone": "",
                            "virtual_company": "",
                            "virtual_delivery_date": "",
                            "virtual_delivery_time": "",
                        }
                    ],
                }
            ]
        },
        "billing_address": {
            "address_line_1": "",
            "telephone": None,
            "city": "",
            "postal_code": "",
            "country": "",
            "country_id": "",
            "country_name": "",
            "region": "",
            "region_name": "",
            "region_id": "",
        },
        "domain": domain,
    }


def place_order_for_voucher(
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
    payment_mode: str,
    dry_run: bool = False,
) -> dict[str, Any]:
    """Run Cart_create_customer_details -> Cart_create_new -> update-recpient-details ->
    add-customer-details-copy -> get-cart-total -> get-payment-new."""
    full_name = f"{customer_first_name} {customer_last_name}".strip()

    # 1. Cart_create_customer_details
    cart_cust = post_step(
        headers,
        f"Cart Customer Init ({payment_mode})",
        "/konect/v1/connectors/sync/Cart_create_customer_details/",
        {
            "organisation": None,
            "customer_id": customer_id,
            "is_complimentary": False,
            "domain": domain,
        },
        origin=origin,
        dry_run=dry_run,
    )

    # 2. Cart_create_new
    cart_new = post_step(
        headers,
        f"Cart Create New ({payment_mode})",
        "/konect/v1/connectors/sync/Cart_create_new/",
        {
            "organisation": None,
            "customer_id": customer_id,
            "is_complimentary": False,
            "domain": domain,
        },
        origin=origin,
        dry_run=dry_run,
    )

    cart_id = (
        _extract_value(cart_new, "cart_id", "cartId", "quote_id", "id")
        or _extract_value(cart_cust, "cart_id", "cartId", "quote_id", "id")
        or 0
    )

    # 3. update-recpient-details (adds SKU & qty into cartItems.groups)
    cart_items_payload = build_cart_items_payload(
        cart_id=cart_id,
        sku=sku,
        full_name=full_name,
        first_name=customer_first_name,
        last_name=customer_last_name,
        email=customer_email,
        domain=domain,
    )
    post_step(
        headers,
        f"Add Item & Recipient ({payment_mode})",
        "/konect/v1/connectors/sync/update-recpient-details/",
        cart_items_payload,
        origin=origin,
        dry_run=dry_run,
    )

    # 4. add-customer-details-copy
    post_step(
        headers,
        f"Confirm Customer & Billing ({payment_mode})",
        "/konect/v1/connectors/sync/add-customer-details-copy/",
        cart_items_payload,
        origin=origin,
        dry_run=dry_run,
    )

    # 5. get-cart-total
    totals = post_step(
        headers,
        f"Get Cart Total ({payment_mode})",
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
        dry_run=dry_run,
    )

    grand_total = _extract_value(totals, "grand_total", "amount") or price
    subtotal = _extract_value(totals, "subtotal", "total_amount") or price

    # 6. get-payment-new
    payment_resp = post_step(
        headers,
        f"Place Order ({payment_mode})",
        "/konect/v1/connectors/sync/get-payment-new/",
        {
            "amount": str(grand_total),
            "cartId": cart_id,
            "cart_id": cart_id,
            "subtotal": str(subtotal),
            "coupon_id": None,
            "grand_total": str(grand_total),
            "orderPayload": [{"issue_type": "standard"}],
            "organisation": "",
            "payment_mode": payment_mode,
            "total_amount": str(subtotal),
            "voucher_code": None,
            "customer_name": full_name,
            "customer_email": customer_email,
            "voucher_amount": None,
            "is_complimentary": False,
            "complementary_code": "100 percent discount 572",
            "complimentary_reason": None,
            "domain": domain,
        },
        origin=origin,
        dry_run=dry_run,
    )

    if not dry_run:
        record_item(
            "orders",
            {
                "sku": sku,
                "cart_id": cart_id,
                "customer_id": customer_id,
                "payment_mode": payment_mode,
                "grand_total": grand_total,
                "response": payment_resp,
            },
        )
    return payment_resp


def place_complimentary_order(
    headers: dict[str, str],
    *,
    origin: str,
    domain: str,
    customer_first_name: str,
    customer_last_name: str,
    customer_email: str,
    sku: str,
    complimentary_reason: str = "Automated complimentary voucher test",
    dry_run: bool = False,
) -> dict[str, Any]:
    """Place a complimentary voucher order via Cart_create_for_complimentary_order -> complimentary_order_api."""
    full_name = f"{customer_first_name} {customer_last_name}".strip()

    cart_resp = post_step(
        headers,
        "Cart Create (complimentary)",
        "/konect/v1/connectors/sync/Cart_create_for_complimentary_order/",
        {
            "organisation": None,
            "customer_id": None,
            "is_complimentary": True,
            "domain": domain,
        },
        origin=origin,
        dry_run=dry_run,
    )
    cart_id = _extract_value(cart_resp, "cart_id", "cartId", "quote_id", "id") or 0

    payload = build_cart_items_payload(
        cart_id=cart_id,
        sku=sku,
        full_name=full_name,
        first_name=customer_first_name,
        last_name=customer_last_name,
        email=customer_email,
        domain=domain,
        is_complimentary=True,
    )
    payload["complimentary_reason"] = complimentary_reason
    payload["first_name"] = full_name
    payload["email"] = customer_email

    order_resp = post_step(
        headers,
        "Place Complimentary Order",
        "/sl-api/process/webapi_handler/complimentary_order_api",
        payload,
        origin=origin,
        dry_run=dry_run,
    )

    if not dry_run:
        record_item(
            "orders",
            {
                "sku": sku,
                "cart_id": cart_id,
                "customer_id": None,
                "payment_mode": "complimentary",
                "complimentary_reason": complimentary_reason,
                "response": order_resp,
            },
        )
    return order_resp


def parse_args() -> argparse.Namespace:
    cfg = load_config()
    cust = cfg["customer"]
    parser = argparse.ArgumentParser(
        description="Create/select RYSE vouchers and place orders using config.json defaults."
    )
    parser.add_argument("--origin", default=ORIGIN, help="Base origin URL")
    parser.add_argument("--org-id", type=int, default=ORGANISATION_ID, help="Organisation ID")
    parser.add_argument("--user-pk", type=int, default=USER_PK, help="User PK")
    parser.add_argument("--token", default=AUTH_TOKEN, help="Auth token")
    parser.add_argument("--domain", default=cfg["domain"], help="Store domain (from config.json)")
    parser.add_argument("--customer-id", type=int, default=0, help="Existing customer ID")
    parser.add_argument("--first-name", default=cust["first_name"], help="Customer first name")
    parser.add_argument("--last-name", default=cust["last_name"], help="Customer last name")
    parser.add_argument("--email", default=cust["email"], help="Customer email")
    parser.add_argument("--price", type=int, default=int(cfg["price"]), help="Voucher price")
    parser.add_argument("--sku", default="", help="Specific existing SKU to order (skips state lookup)")
    parser.add_argument(
        "--create-voucher",
        action="store_true",
        default=not bool(cfg["use_existing_data"]),
        help="Create new data instead of reusing existing data (overrides config.json use_existing_data)",
    )
    parser.add_argument(
        "--payment-mode",
        choices=["standard", "complimentary", "both", "cash", "card", "all"],
        default=cfg["payment_mode"],
        help="Order type: standard or complimentary (from config.json)",
    )
    parser.add_argument(
        "--pay-method",
        choices=["cash", "credit_card", "card", "voucher"],
        default=cfg.get("pay_method", "credit_card"),
        help="Payment method for standard orders (from config.json)",
    )
    parser.add_argument("--reason", default=cfg["complimentary_reason"], help="Reason for complimentary order")
    parser.add_argument("--count", type=int, default=int(cfg["order_count"]), help="Orders per mode (from config.json)")
    parser.add_argument("--dry-run", action="store_true", help="Print payloads without calling order endpoints")
    approve_grp = parser.add_mutually_exclusive_group()
    approve_grp.add_argument("--approve", dest="approve", action="store_true", default=None, help="Auto-approve created offline/complimentary order")
    approve_grp.add_argument("--no-approve", dest="approve", action="store_false", help="Skip approval prompt after creating order")
    return parser.parse_args()


def maybe_approve_order(
    headers: dict[str, str],
    *,
    origin: str,
    org_id: int,
    user_pk: int,
    mode: str,
    before_pks: set[Any],
    target_ref: str = "",
    auto_approve: bool | None = None,
) -> None:
    """Optionally approve a newly created complimentary or offline cash order."""
    if mode not in ("complimentary", "cash"):
        return
    if auto_approve is False:
        return
    if auto_approve is None:
        if not sys.stdin.isatty():
            return
        try:
            ans = input(ctext(f"\nApprove this {mode} order now? [y/N]: ", BOLD + YELLOW)).strip().lower()
        except EOFError:
            return
        if ans not in ("y", "yes"):
            print(ctext("Skipping order approval.", YELLOW))
            return

    from payout_tester import approve_complimentary, approve_offline_standard, fetch_orders

    print(ctext("Waiting 10s for order to appear in fetch_orders/...", YELLOW))
    time.sleep(10)
    matched = None
    for _ in range(4):
        for row in fetch_orders(headers, origin, org_id, user_pk):
            if target_ref and row.get("reference_id") == target_ref:
                matched = row
                break
            if not target_ref and row.get("pk") not in before_pks:
                matched = row
                break
        if matched:
            break
        time.sleep(5)

    if not matched:
        print(ctext("Could not find newly created order in fetch_orders/ to approve.", RED))
        return

    ref_id = matched["reference_id"]
    if mode == "complimentary":
        approve_complimentary(headers, origin, org_id, user_pk, ref_id)
    elif matched.get("order_status") not in ("Confirmed", "Processing", "Complete"):
        approve_offline_standard(headers, origin, org_id, user_pk, matched)
    else:
        print(ctext(f"Order {ref_id} is already {matched.get('order_status')}.", GREEN))


def print_timing_summary(total_elapsed: float) -> None:
    """Print per-API timing breakdown and total flow time."""
    print(ctext("\n=== API Timing Summary ===", BOLD + CYAN))
    for step_name, path, status, elapsed in API_TIMINGS:
        color = GREEN if 200 <= status < 300 else RED
        print(f"  {elapsed:6.3f}s | HTTP {ctext(str(status), color)} | {step_name} ({path})")
    print(ctext(f"  Total Flow Time: {total_elapsed:.3f}s", BOLD + GREEN))


def main() -> int:
    args = parse_args()
    flow_start = time.perf_counter()
    headers = build_headers(
        origin=args.origin,
        org_id=args.org_id,
        auth_token=args.token,
    )

    state = load_state()

    matched_cust = next(
        (
            c for c in state["customers"]
            if c.get("email") == args.email and c.get("domain") == args.domain and c.get("origin") == args.origin
        ),
        None,
    )
    if args.customer_id:
        customer_id = args.customer_id
    elif matched_cust:
        customer_id = int(matched_cust["customer_id"])
        print(ctext(f"Reusing saved customer_id={customer_id} for {args.email} ({args.origin}, {args.domain})", CYAN))
    else:
        customer_id = lookup_or_create_customer(
            headers,
            first_name=args.first_name,
            last_name=args.last_name,
            email=args.email,
            domain=args.domain,
            origin=args.origin,
            dry_run=args.dry_run,
        )

    suffix = int(time.time())

    # Fetch product listing via product_get/
    listing = fetch_product_listing(headers, domain=args.domain, origin=args.origin, dry_run=args.dry_run)
    print(ctext(f"product_get/ returned {len(listing)} items.", CYAN))

    # Pick an existing voucher from --sku, created_state.json, or product_get/ unless --create-voucher is set
    existing_sku = args.sku
    existing_price: int | float = args.price
    if not args.create_voucher and not existing_sku:
        if state["vouchers"]:
            existing_sku = state["vouchers"][-1]["sku"]
            existing_price = state["vouchers"][-1].get("price", args.price)
        else:
            for item in listing:
                if item.get("voucher_type") == "Voucher" and item.get("sku"):
                    existing_sku = str(item["sku"])
                    existing_price = item.get("price", args.price)
                    break

    selected_outlets: list[dict[str, Any]] = []
    service_cat: dict[str, Any] = {}
    if args.create_voucher or not existing_sku:
        t0 = time.perf_counter()
        outlets_raw = fetch_outlets(headers)
        API_TIMINGS.append(("Fetch Outlets", "/api/v1/fetch-outlets/", 200, time.perf_counter() - t0))
        t0 = time.perf_counter()
        categories_raw = fetch_categories(headers)
        API_TIMINGS.append(("Fetch Categories", "/konect/v1/connectors/sync/Get-outletss-categorys/", 200, time.perf_counter() - t0))
        selected_outlets = [format_outlet(outlets_raw[0])]
        _, service_cat = resolve_categories(categories_raw)

    pay_method_map = {"credit_card": "card", "card": "card", "cash": "cash", "voucher": "voucher"}
    resolved_pay_method = pay_method_map[args.pay_method]

    if args.payment_mode == "standard":
        modes = [resolved_pay_method]
    elif args.payment_mode == "both":
        modes = ["cash", "card"]
    elif args.payment_mode == "all":
        modes = ["cash", "card", "complimentary"]
    else:
        modes = [args.payment_mode]

    for mode in modes:
        for run_idx in range(1, args.count + 1):
            if not args.create_voucher and existing_sku:
                sku = existing_sku
                order_price = existing_price
                print(ctext(f"\n[{run_idx}/{args.count}] Using existing voucher SKU={sku} for {mode} order", CYAN))
            else:
                sku = f"voucher-{mode}-{suffix}-{run_idx}"
                order_price = args.price
                voucher_payload = build_voucher_payload(
                    name=f"Test Voucher {mode.upper()} {suffix} {run_idx}",
                    sku=sku,
                    price=args.price,
                    outlets=selected_outlets,
                    categories=[service_cat],
                    service_charge=True,
                    org_id=args.org_id,
                    user_pk=args.user_pk,
                )
                print(ctext(f"\n=== [{run_idx}/{args.count}] Creating Voucher for {mode.upper()} Order ===", BOLD + CYAN))
                t0 = time.perf_counter()
                create_product(headers, voucher_payload, dry_run=args.dry_run)
                if not args.dry_run:
                    API_TIMINGS.append((f"Create Voucher ({mode} #{run_idx})", "/konect/v1/connectors/sync/add-voucher-config/", 201, time.perf_counter() - t0))
                    record_item("vouchers", {"sku": sku, "service_charge": True, "price": args.price})
                    print(ctext("Waiting 15s for async infinite-stock sync before ordering...", YELLOW))
                    time.sleep(15)

            before_pks: set[Any] = set()
            if not args.dry_run and args.approve is not False and mode in ("complimentary", "cash"):
                from payout_tester import fetch_orders
                before_pks = {o.get("pk") for o in fetch_orders(headers, args.origin, args.org_id, args.user_pk)}

            target_ref = ""
            if mode == "complimentary":
                comp_resp = place_complimentary_order(
                    headers,
                    origin=args.origin,
                    domain=args.domain,
                    customer_first_name=args.first_name,
                    customer_last_name=args.last_name,
                    customer_email=args.email,
                    sku=sku,
                    complimentary_reason=args.reason,
                    dry_run=args.dry_run,
                )
                res = comp_resp.get("results", []) if isinstance(comp_resp, dict) else []
                target_ref = res[1] if len(res) > 1 else ""
            else:
                place_order_for_voucher(
                    headers,
                    origin=args.origin,
                    domain=args.domain,
                    customer_id=customer_id,
                    customer_first_name=args.first_name,
                    customer_last_name=args.last_name,
                    customer_email=args.email,
                    sku=sku,
                    price=order_price,
                    payment_mode=mode,
                    dry_run=args.dry_run,
                )

            if not args.dry_run:
                maybe_approve_order(
                    headers,
                    origin=args.origin,
                    org_id=args.org_id,
                    user_pk=args.user_pk,
                    mode=mode,
                    before_pks=before_pks,
                    target_ref=target_ref,
                    auto_approve=args.approve,
                )

    if not args.dry_run:
        print_timing_summary(time.perf_counter() - flow_start)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
