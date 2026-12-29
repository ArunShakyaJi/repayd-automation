"""Run all non-card payout test cases and print a consolidated Pass/Fail summary.

Cases covered (org 1201, celloh2o):
1. Product offline (cash)
2. Monetary voucher (Open Value) offline (cash) [TC-021]
3. Normal/Service voucher (Spa & Wellness) offline (cash)
4. Complimentary monetary voucher [TC-022]
5. Complimentary normal/service voucher
6. Partial voucher (50) + offline (50 cash) [TC-050 style]
7. Full voucher (100) payment [TC-051 style]
"""

from __future__ import annotations

import sys
import time
from decimal import Decimal as D
from pathlib import Path
from typing import Any

if str(Path(__file__).resolve().parent) not in sys.path:
    sys.path.insert(0, str(Path(__file__).resolve().parent))

from config_loader import load_config
from create_products import AUTH_TOKEN, ORGANISATION_ID, ORIGIN, USER_PK, build_headers
from order_vouchers import lookup_or_create_customer, place_complimentary_order, place_order_for_voucher
from payout_tester import (
    AGGREGATE_TOKEN,
    MAGENTO_TOKEN,
    approve_complimentary,
    approve_offline_standard,
    build_agg_headers,
    fetch_latest_monetary_voucher,
    fetch_magento_order,
    fetch_orders,
    place_voucher_plus_offline_order,
    q,
    run_select_337,
)
from state_store import load_state
from watch_logs import BOLD, CYAN, GREEN, RED, YELLOW, ctext


def wait_for_order(headers: dict[str, str], before_pks: set[Any], target_ref: str = "") -> dict[str, Any]:
    """Wait 10s then poll fetch_orders until the new order appears."""
    time.sleep(10)
    for _ in range(4):
        for row in fetch_orders(headers, ORIGIN, ORGANISATION_ID, USER_PK):
            if target_ref and row.get("reference_id") == target_ref:
                return row
            if not target_ref and row.get("pk") not in before_pks:
                return row
        time.sleep(5)
    raise RuntimeError("New order did not appear in fetch_orders/.")


def wait_for_payouts(agg_headers: dict[str, str], order_pk: Any) -> tuple[list[dict[str, Any]], list[dict[str, Any]]]:
    """Wait 10s then poll Query 337 for orderitempayouts and voucherpayouts."""
    time.sleep(10)
    sql_item = f"SELECT * FROM orderitempayouts WHERE organisation_id = {ORGANISATION_ID} AND orders_id = {order_pk};"
    item_rows: list[dict[str, Any]] = []
    for _ in range(3):
        res = run_select_337(agg_headers, ORIGIN, ORGANISATION_ID, sql_item, f"itempayouts {order_pk}")
        item_rows = res.get("results", []) if isinstance(res, dict) else []
        if item_rows:
            break
        time.sleep(10)

    sql_vch = f"SELECT * FROM voucherpayouts WHERE organisation_id = {ORGANISATION_ID} AND orders_id = {order_pk};"
    vres = run_select_337(agg_headers, ORIGIN, ORGANISATION_ID, sql_vch, f"voucherpayouts {order_pk}")
    vch_rows = vres.get("results", []) if isinstance(vres, dict) else []
    return item_rows, vch_rows


def check_case(
    case_name: str,
    order_row: dict[str, Any],
    mg_items: list[dict[str, Any]],
    item_rows: list[dict[str, Any]],
    vch_rows: list[dict[str, Any]],
    *,
    voucher_paid: D = D("0.00"),
    is_complimentary: bool = False,
    expect_voucher_row: bool = True,
) -> dict[str, Any]:
    """Compare actual DB rows against settlement rules and return structured findings."""
    issues: list[str] = []
    ref_id = order_row.get("reference_id")
    order_pk = order_row.get("pk")

    if not item_rows:
        return {"case": case_name, "ref": ref_id, "pk": order_pk, "status": "FAIL", "issues": ["Missing orderitempayouts row"]}

    row = item_rows[0]
    mg = mg_items[0] if mg_items else {}

    mg_price = q(mg.get("base_price", row.get("item_base_price", 0)))
    mg_sc = q((mg.get("extension_attributes") or {}).get("mageworx_fee_total") or 0)
    mg_tax = q(mg.get("tax_amount", 0)) + q((mg.get("extension_attributes") or {}).get("mageworx_tax_amount") or 0)
    exp_base = mg_price + mg_sc if not is_complimentary else mg_price
    exp_gross = exp_base + mg_tax

    if is_complimentary:
        exp_ryse_fee = D("0.00")
        exp_payout = D("0.00")
    else:
        non_voucher_ratio = (exp_gross - voucher_paid) / exp_gross if exp_gross > 0 else D("0")
        exp_ryse_fee = q(exp_base * D("0.04") * non_voucher_ratio)
        exp_payout = -exp_ryse_fee

    def cmp(label: str, exp: D, act_raw: Any) -> None:
        if act_raw is None:
            issues.append(f"{label}: expected {exp}, actual NULL")
            return
        act = q(act_raw)
        if act != exp:
            issues.append(f"{label}: expected {exp}, actual {act}")

    cmp("item_base_price", exp_base, row.get("item_base_price"))
    cmp("item_tax", mg_tax, row.get("item_tax"))
    cmp("item_gross", exp_gross, row.get("item_gross"))
    cmp("received_by_ryse", D("0.00"), row.get("received_by_ryse"))
    cmp("gateway_fee", D("0.00"), row.get("gateway_fee"))
    cmp("ryse_fee", exp_ryse_fee, row.get("ryse_fee"))
    cmp("property_payout", exp_payout, row.get("property_payout"))
    cmp("treasury_amount", D("0.00"), row.get("treasury_amount"))

    if expect_voucher_row:
        if not vch_rows:
            issues.append("voucherpayouts: missing Voucher Issued row")
        else:
            vr = vch_rows[0]
            if vr.get("treasury_closing_balance") is None:
                issues.append("voucherpayouts.treasury_closing_balance: expected 0.00, actual NULL")
            cmp("voucherpayouts.payout", exp_payout, vr.get("payout"))

    return {
        "case": case_name,
        "ref": ref_id,
        "pk": order_pk,
        "status": "PASS" if not issues else "FAIL",
        "issues": issues,
    }


def main() -> int:
    cfg = load_config()
    cust = cfg["customer"]
    headers = build_headers(origin=ORIGIN, org_id=ORGANISATION_ID, auth_token=AUTH_TOKEN)
    agg_headers = build_agg_headers(AGGREGATE_TOKEN, ORGANISATION_ID)
    state = load_state()

    matching_cust = next((c for c in state["customers"] if c.get("email") == cust["email"]), None)
    cid = int(
        matching_cust["customer_id"]
        if matching_cust
        else lookup_or_create_customer(
            headers,
            first_name=cust["first_name"],
            last_name=cust["last_name"],
            email=cust["email"],
            domain=cfg["domain"],
            origin=ORIGIN,
        )
    )

    cases = [
        ("1. Product Offline (cash)", "prod-with-sc-1798271029", 5000, "cash", D("0.00"), False),
        ("2. Monetary Voucher Offline (TC-021)", "voucher-no-sc-1798302162", 100, "cash", D("0.00"), True),
        ("3. Service Voucher Offline", "voucher-with-sc-1798302162", 100, "cash", D("0.00"), True),
        ("4. Complimentary Monetary Voucher (TC-022)", "voucher-no-sc-1798302162", 100, "complimentary", D("0.00"), True),
        ("5. Complimentary Service Voucher", "voucher-with-sc-1798302162", 100, "complimentary", D("0.00"), True),
        ("6. Voucher (50) + Offline (50) (TC-050)", "voucher-no-sc-1798302162", 100, "voucher_cash", D("50.00"), True),
        ("7. Full Voucher (100) (TC-051)", "voucher-no-sc-1798302162", 100, "voucher_cash", D("100.00"), True),
    ]

    summary: list[dict[str, Any]] = []

    for name, sku, price, mode, v_amt, is_vch in cases:
        print(ctext(f"\n==================== {name} ====================", BOLD + CYAN))
        before_pks = {o.get("pk") for o in fetch_orders(headers, ORIGIN, ORGANISATION_ID, USER_PK)}
        target_ref = ""

        if mode == "complimentary":
            resp = place_complimentary_order(
                headers,
                origin=ORIGIN,
                domain=cfg["domain"],
                customer_first_name=cust["first_name"],
                customer_last_name=cust["last_name"],
                customer_email=cust["email"],
                sku=sku,
                complimentary_reason=f"Suite {name}",
            )
            res = resp.get("results", [])
            target_ref = res[1] if len(res) > 1 else ""
        elif mode == "voucher_cash":
            src = fetch_latest_monetary_voucher(agg_headers, ORIGIN, ORGANISATION_ID, min_balance=int(v_amt))
            place_voucher_plus_offline_order(
                headers,
                origin=ORIGIN,
                domain=cfg["domain"],
                customer_id=cid,
                customer_first_name=cust["first_name"],
                customer_last_name=cust["last_name"],
                customer_email=cust["email"],
                sku=sku,
                price=price,
                voucher_code=src["voucher_code"],
                voucher_amount=int(v_amt),
            )
        else:
            place_order_for_voucher(
                headers,
                origin=ORIGIN,
                domain=cfg["domain"],
                customer_id=cid,
                customer_first_name=cust["first_name"],
                customer_last_name=cust["last_name"],
                customer_email=cust["email"],
                sku=sku,
                price=price,
                payment_mode="cash",
            )

        matched = wait_for_order(headers, before_pks, target_ref)
        ref_id = matched["reference_id"]
        order_pk = matched["pk"]

        if mode == "complimentary":
            approve_complimentary(headers, ORIGIN, ORGANISATION_ID, USER_PK, ref_id)
        elif matched.get("order_status") not in ("Confirmed", "Processing", "Complete"):
            approve_offline_standard(headers, ORIGIN, ORGANISATION_ID, USER_PK, matched)

        mg_order = fetch_magento_order(ORIGIN, MAGENTO_TOKEN, ref_id) if MAGENTO_TOKEN else {}
        mg_items = mg_order.get("items", [])
        item_rows, vch_rows = wait_for_payouts(agg_headers, order_pk)

        if mode == "voucher_cash":
            sql_redeem = (
                f"SELECT id, voucher_id, orders_id, redeem_order_id, order_item_id, redeemed_amount, payout "
                f"FROM voucherpayouts WHERE organisation_id = {ORGANISATION_ID} AND redeem_order_id = {order_pk};"
            )
            r_res = run_select_337(agg_headers, ORIGIN, ORGANISATION_ID, sql_redeem, f"redeem check {order_pk}")
            redeem_rows = r_res.get("results", []) if isinstance(r_res, dict) else []
        else:
            redeem_rows = []

        report = check_case(
            name,
            matched,
            mg_items,
            item_rows,
            vch_rows,
            voucher_paid=v_amt,
            is_complimentary=(mode == "complimentary"),
            expect_voucher_row=is_vch,
        )
        if mode == "voucher_cash" and not redeem_rows:
            report["status"] = "FAIL"
            report["issues"].append(f"voucherpayouts: no Redeemed row found with redeem_order_id={order_pk}")

        summary.append(report)

    print(ctext("\n==================== CONSOLIDATED SUITE REPORT ====================", BOLD + CYAN))
    for r in summary:
        tag = ctext("PASS", GREEN + BOLD) if r["status"] == "PASS" else ctext("FAIL", RED + BOLD)
        print(f"[{tag}] {r['case']} | Order {r['ref']} (pk={r['pk']})")
        for iss in r["issues"]:
            print(ctext(f"       - {iss}", YELLOW))

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
