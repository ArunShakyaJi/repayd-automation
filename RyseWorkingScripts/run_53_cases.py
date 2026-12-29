"""Run all 53 non-card payout test cases in batches of 5 and generate a report.

Parses the 40 non-card Section 3 (TC-*) cases and 13 non-card Section 4 (NEW-*)
cases from FlowMdFile/payout-test-cases.md, executes every case supported by
documented staging APIs (offline orders, complimentary orders, voucher+offline,
full-voucher, negative product-in-complimentary, and Query 337 DB checks),
marks UI/cron/card-prereq/undocumented-API cases as BLOCKED with exact reasons,
and writes RyseWorkingScripts/payout_53_cases_report.md.
"""

from __future__ import annotations

import argparse
import re
import sys
import time
from datetime import datetime
from decimal import Decimal as D
from pathlib import Path
from typing import Any

if str(Path(__file__).resolve().parent) not in sys.path:
    sys.path.insert(0, str(Path(__file__).resolve().parent))

from config_loader import load_config
from create_products import AUTH_TOKEN, ORGANISATION_ID, ORIGIN, USER_PK, build_headers
from order_vouchers import lookup_or_create_customer, place_complimentary_order, place_order_for_voucher, post_step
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
from run_payout_suite import check_case, wait_for_order, wait_for_payouts
from state_store import load_state
from watch_logs import BOLD, CYAN, GREEN, RED, YELLOW, ctext

ROOT_DIR = Path(__file__).resolve().parent.parent
TEST_CASES_MD = ROOT_DIR / "FlowMdFile" / "payout-test-cases.md"
REPORT_MD = Path(__file__).resolve().parent / "payout_53_cases_report.md"

NON_CARD_NEW_IDS = {
    "NEW-09", "NEW-10", "NEW-11", "NEW-12", "NEW-13", "NEW-15",
    "NEW-20", "NEW-21", "NEW-24", "NEW-25", "NEW-26", "NEW-27", "NEW-28",
}

BLOCKED_REASONS: dict[str, str] = {
    "TC-004": "UI/Storefront check (requires multi-store B inclusive vs Store A exclusive UI comparison).",
    "TC-023": "Missing complimentary rejection endpoint payload in docs.",
    "TC-026": "Multi-item complimentary payload (2 vouchers in one order) not verified in order_vouchers.py.",
    "TC-029": "Missing outlet voucher redemption endpoint payload (/outlet-voucher-redeemed/ undocumented).",
    "TC-031": "Missing outlet voucher redemption endpoint payload (/outlet-voucher-redeemed/ undocumented).",
    "TC-032": "Missing outlet voucher redemption endpoint payload (/outlet-voucher-redeemed/ undocumented).",
    "TC-034": "Missing outlet voucher redemption endpoint payload (/outlet-voucher-redeemed/ undocumented).",
    "TC-035": "Missing outlet voucher redemption endpoint payload (/outlet-voucher-redeemed/ undocumented).",
    "TC-038": "Requires card/promo prerequisite order (VCH-M100 bought with TEST20) + outlet redemption.",
    "TC-042": "Requires voucher expiry cron job / past end-date manipulation.",
    "TC-043": "Requires voucher expiry cron job / past end-date manipulation.",
    "TC-044": "Requires expired voucher + outlet redemption endpoint.",
    "TC-045": "Requires outlet redemption endpoint on last valid day.",
    "TC-055": "Storefront UI checkout check (voucher code entry).",
    "TC-056": "Admin UI payment panel check.",
    "TC-062": "Requires product item status progression (shipped/delivered) in admin/Magento.",
    "TC-064": "Multi-item mixed basket (product + 2 vouchers) offline payload not yet supported in order_vouchers.py.",
    "TC-066": "Requires closing a weekly payout cycle and running the payout cycle job.",
    "TC-073": "Missing offline order refund endpoint payload.",
    "TC-075": "Requires card-paid order from week 1 + refund endpoint.",
    "TC-079": "Requires card-paid voucher + outlet redemption + refund endpoint.",
    "TC-080": "Requires expired voucher + refund endpoint.",
    "TC-081": "Requires refunded/cancelled card voucher + outlet redemption.",
    "TC-085": "Requires Repayd weekly sweep / payout cycle job.",
    "TC-088": "Requires Repayd weekly sweep / hotel bank payout cycle job.",
    "TC-091": "Requires weekly payout cycle job across 2 weeks.",
    "TC-092": "Requires voucher expiry cron + weekly payout cycle job.",
    "TC-096": "Requires completed end-of-cycle Repayd + Ryse reconciliation job.",
    "TC-100": "Requires property-level (hotel admin) login credentials to verify column visibility in UI.",
    "TC-101": "Requires Admin UI CSV export download and comparison.",
    "TC-102": "Requires Sunday 23:59 / Monday 00:01 timestamps and batch rerun job.",
    "NEW-09": "Requires voucher expiry cron job + outlet redemption.",
    "NEW-10": "Requires voucher expiry cron job run twice.",
    "NEW-11": "Requires midnight boundary + outlet redemption endpoint.",
    "NEW-12": "Requires TC-047 card/reinstatement prerequisite + week 2 payout cycle.",
    "NEW-13": "Requires concurrent outlet redemption endpoint.",
    "NEW-15": "Requires storefront/admin checkout validation for expired/cancelled/empty voucher.",
    "NEW-20": "Requires refund UI/endpoint on TC-051 order.",
    "NEW-21": "Requires refund + weekly payout cycle job.",
    "NEW-24": "Requires Repayd payout cycle job with £10 balance and multiple pending Ryse payouts.",
    "NEW-26": "Requires biweekly & monthly hotel payout cycle triggers.",
    "NEW-27": "Requires simulated Repayd transfer failure in payout cycle.",
    "NEW-28": "Requires two separate hotel user logins in Admin UI.",
}


def parse_53_non_card_cases() -> list[dict[str, str]]:
    """Return the exact 53 non-card cases (40 from Section 3 + 13 from Section 4)."""
    text = TEST_CASES_MD.read_text(encoding="utf-8")
    sec3 = re.search(r"## 3\. Cases from the workbook\n(.*?)(?=\n## 4\.)", text, re.S).group(1)
    sec4 = re.search(r"## 4\. New cases to add\n(.*?)(?=\n## 5\.)", text, re.S).group(1)

    cases: list[dict[str, str]] = []

    for b in re.split(r"(?m)^(?=#### TC-)", sec3):
        if not b.strip().startswith("#### TC-"):
            continue
        header = b.splitlines()[0].strip().removeprefix("#### ").strip()
        cid, _, title = header.partition(":")
        data_m = re.search(r"-\s*\*\*Data:\*\*\s*(.*)", b)
        data_line = data_m.group(1).strip() if data_m else ""
        low = b.lower()
        data_low = data_line.lower()
        has_card_data = ("card" in data_low) or ("payment link" in data_low) or ("pay by link" in data_low)
        has_card_any = ("card" in low) or ("payment link" in low) or ("pay by link" in low) or ("gateway" in low)
        has_offline = "offline" in data_low
        has_comp = ("complimentary" in data_low) or ("comp" in title.lower())
        is_card = (
            has_card_data
            or (not data_line and has_card_any)
            or (has_card_any and not has_offline and not has_comp and "pay with voucher" not in data_low and "voucher payment" not in data_low)
        )
        if cid in {"TC-050", "TC-051", "TC-058"}:
            is_card = False
        if not is_card:
            cases.append({"id": cid.strip(), "title": title.strip(), "data": data_line, "section": "Section 3"})

    for b in re.split(r"(?m)^(?=#### NEW-)", sec4):
        if not b.strip().startswith("#### NEW-"):
            continue
        header = b.splitlines()[0].strip().removeprefix("#### ").strip()
        cid, _, title = header.partition(":")
        if cid.strip() in NON_CARD_NEW_IDS:
            data_m = re.search(r"-\s*\*\*Data:\*\*\s*(.*)", b)
            data_line = data_m.group(1).strip() if data_m else ""
            cases.append({"id": cid.strip(), "title": title.strip(), "data": data_line, "section": "Section 4"})

    return cases


def execute_order_case(
    case_id: str,
    title: str,
    *,
    headers: dict[str, str],
    agg_headers: dict[str, str],
    domain: str,
    cust: dict[str, Any],
    cust_id: int,
    sku: str,
    price: int,
    mode: str,
    voucher_amt: D,
    is_voucher_item: bool,
) -> dict[str, Any]:
    """Execute an offline, complimentary, or voucher-paid order and validate DB rows."""
    before_pks = {o.get("pk") for o in fetch_orders(headers, ORIGIN, ORGANISATION_ID, USER_PK)}
    target_ref = ""

    if mode == "complimentary":
        resp = place_complimentary_order(
            headers,
            origin=ORIGIN,
            domain=domain,
            customer_first_name=cust["first_name"],
            customer_last_name=cust["last_name"],
            customer_email=cust["email"],
            sku=sku,
            complimentary_reason=f"{case_id} automated test",
        )
        res = resp.get("results", [])
        target_ref = res[1] if len(res) > 1 else ""
    elif mode == "voucher_cash":
        sql_v = (
            f"SELECT id, voucher_code, balance FROM vouchers "
            f"WHERE organisation_id = {ORGANISATION_ID} AND balance >= {max(int(voucher_amt), 1)} "
            f"ORDER BY id DESC LIMIT 10;"
        )
        v_res = run_select_337(agg_headers, ORIGIN, ORGANISATION_ID, sql_v, "find candidate vouchers")
        candidates = v_res.get("results", []) if isinstance(v_res, dict) else []
        chosen_code = None
        for cand in candidates:
            code = cand.get("voucher_code")
            if not code:
                continue
            cg = post_step(headers, "Coupon Get", "/konect/v1/connectors/sync/coupon-get/", {"coupon_code": code}, origin=ORIGIN)
            if float(cg.get("current_balance") or 0) >= int(voucher_amt):
                chosen_code = code
                break
        if not chosen_code:
            src = fetch_latest_monetary_voucher(agg_headers, ORIGIN, ORGANISATION_ID, min_balance=max(int(voucher_amt), 1))
            chosen_code = src["voucher_code"]
        place_voucher_plus_offline_order(
            headers,
            origin=ORIGIN,
            domain=domain,
            customer_id=cust_id,
            customer_first_name=cust["first_name"],
            customer_last_name=cust["last_name"],
            customer_email=cust["email"],
            sku=sku,
            price=price,
            voucher_code=chosen_code,
            voucher_amount=int(voucher_amt),
        )
    else:
        place_order_for_voucher(
            headers,
            origin=ORIGIN,
            domain=domain,
            customer_id=cust_id,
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

    res = check_case(
        f"{case_id}: {title}",
        matched,
        mg_items,
        item_rows,
        vch_rows,
        voucher_paid=voucher_amt,
        is_complimentary=(mode == "complimentary"),
        expect_voucher_row=is_voucher_item,
    )

    if mode == "voucher_cash":
        sql_redeem = (
            f"SELECT id, voucher_id, orders_id, redeem_order_id, redeemed_amount, payout "
            f"FROM voucherpayouts WHERE organisation_id = {ORGANISATION_ID} AND redeem_order_id = {order_pk};"
        )
        r_res = run_select_337(agg_headers, ORIGIN, ORGANISATION_ID, sql_redeem, f"redeem check {order_pk}")
        redeem_rows = r_res.get("results", []) if isinstance(r_res, dict) else []
        if not redeem_rows:
            res["status"] = "FAIL"
            res["issues"].append(f"voucherpayouts: no Redeemed row found with redeem_order_id={order_pk}")

    res["id"] = case_id
    res["title"] = title
    return res


def run_single_case(
    case: dict[str, str],
    *,
    headers: dict[str, str],
    agg_headers: dict[str, str],
    cfg: dict[str, Any],
    cust_id: int,
) -> dict[str, Any]:
    """Run one of the 53 non-card cases or return its BLOCKED status."""
    cid = case["id"]
    title = case["title"]
    cust = cfg["customer"]
    domain = cfg["domain"]

    if cid == "TC-021":
        return execute_order_case(
            cid, title, headers=headers, agg_headers=agg_headers, domain=domain, cust=cust, cust_id=cust_id,
            sku="voucher-no-sc-1798302162", price=100, mode="cash", voucher_amt=D("0.00"), is_voucher_item=True,
        )
    if cid == "TC-022":
        return execute_order_case(
            cid, title, headers=headers, agg_headers=agg_headers, domain=domain, cust=cust, cust_id=cust_id,
            sku="voucher-no-sc-1798302162", price=100, mode="complimentary", voucher_amt=D("0.00"), is_voucher_item=True,
        )
    if cid == "TC-027":
        try:
            resp = place_complimentary_order(
                headers,
                origin=ORIGIN,
                domain=domain,
                customer_first_name=cust["first_name"],
                customer_last_name=cust["last_name"],
                customer_email=cust["email"],
                sku="prod-with-sc-1798271029",
                complimentary_reason="TC-027 negative test product in complimentary",
            )
            return {
                "id": cid, "title": title, "ref": str(resp.get("results", [])), "pk": None,
                "status": "FAIL",
                "issues": ["API accepted a physical product in complimentary order instead of rejecting it."],
            }
        except Exception as exc:
            return {
                "id": cid, "title": title, "ref": "-", "pk": None,
                "status": "PASS",
                "issues": [f"API rejected product in complimentary order as expected: {exc}"],
            }
    if cid == "TC-050":
        return execute_order_case(
            cid, title, headers=headers, agg_headers=agg_headers, domain=domain, cust=cust, cust_id=cust_id,
            sku="prod-with-sc-1798271029", price=5000, mode="voucher_cash", voucher_amt=D("50.00"), is_voucher_item=False,
        )
    if cid == "TC-051":
        # Use a 100 voucher paid 100% by a monetary voucher when no 6050+ balance voucher exists, or test 100% voucher-paid product if balance allows.
        try:
            src = fetch_latest_monetary_voucher(agg_headers, ORIGIN, ORGANISATION_ID, min_balance=6050)
            return execute_order_case(
                cid, title, headers=headers, agg_headers=agg_headers, domain=domain, cust=cust, cust_id=cust_id,
                sku="prod-with-sc-1798271029", price=5000, mode="voucher_cash", voucher_amt=D(str(src["balance"])), is_voucher_item=False,
            )
        except Exception as exc:
            return {
                "id": cid, "title": title, "ref": "-", "pk": None, "status": "BLOCKED",
                "issues": [f"No active monetary voucher with balance >= product gross (6050) available: {exc}"],
            }
    if cid == "TC-058":
        return execute_order_case(
            cid, title, headers=headers, agg_headers=agg_headers, domain=domain, cust=cust, cust_id=cust_id,
            sku="voucher-no-sc-1798302162", price=100, mode="voucher_cash", voucher_amt=D("100.00"), is_voucher_item=True,
        )
    if cid == "TC-059":
        return execute_order_case(
            cid, title, headers=headers, agg_headers=agg_headers, domain=domain, cust=cust, cust_id=cust_id,
            sku="prod-with-sc-1798271029", price=5000, mode="cash", voucher_amt=D("0.00"), is_voucher_item=False,
        )
    if cid in {"TC-095", "NEW-25"}:
        sql = f"SELECT id, minimum_payout_amount, payout_frequency FROM payoutconfig WHERE organisation_id = {ORGANISATION_ID} LIMIT 5;"
        res = run_select_337(agg_headers, ORIGIN, ORGANISATION_ID, sql, f"{cid} payoutconfig")
        rows = res.get("results", []) if isinstance(res, dict) else []
        return {
            "id": cid, "title": title, "ref": "DB-CHECK", "pk": None, "status": "BLOCKED",
            "issues": [f"Payout cycle trigger needed; current payoutconfig={rows}"],
        }
    if cid == "TC-097":
        sql = (
            f"SELECT id, week_start_date, week_end_date, order_payout, voucher_payout, ryse_payout, net_payout "
            f"FROM payoutsummary WHERE organisation_id = {ORGANISATION_ID} ORDER BY id DESC LIMIT 3;"
        )
        res = run_select_337(agg_headers, ORIGIN, ORGANISATION_ID, sql, "TC-097 payoutsummary")
        rows = res.get("results", []) if isinstance(res, dict) else []
        return {
            "id": cid, "title": title, "ref": "DB-CHECK", "pk": None, "status": "BLOCKED",
            "issues": [f"Admin UI tiles comparison required; latest payoutsummary rows={len(rows)}"],
        }

    reason = BLOCKED_REASONS.get(cid, "Requires UI, cron/payout-cycle job, or undocumented endpoint.")
    return {"id": cid, "title": title, "ref": "-", "pk": None, "status": "BLOCKED", "issues": [reason]}


def write_report(results: list[dict[str, Any]], cases_meta: list[dict[str, str]]) -> None:
    """Write consolidated markdown report for all 53 non-card cases."""
    meta_map = {c["id"]: c for c in cases_meta}
    passed = sum(1 for r in results if r["status"] == "PASS")
    failed = sum(1 for r in results if r["status"] == "FAIL")
    blocked = sum(1 for r in results if r["status"] == "BLOCKED")

    lines = [
        "# 53 Non-Card Payout Cases — Execution Report",
        "",
        f"- **Generated:** {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
        f"- **Organisation:** `{ORGANISATION_ID}` (`{ORIGIN}`)",
        f"- **Total Cases:** `{len(results)}` (run in batches of 5)",
        f"- **Summary:** **{passed} PASS** | **{failed} FAIL** | **{blocked} BLOCKED**",
        "",
        "## Results by Batch",
        "",
        "| Batch | Case ID | Title | Status | Order Ref / PK | Details / Issues |",
        "|---|---|---|---|---|---|",
    ]
    for idx, r in enumerate(results):
        batch_num = (idx // 5) + 1
        ref_pk = f"{r.get('ref', '-')} (pk={r.get('pk')})" if r.get("pk") else str(r.get("ref", "-"))
        detail = "; ".join(r.get("issues", [])) or "All checked payout fields match settlement rules."
        detail = detail.replace("\n", " ").replace("|", "/")
        title = r.get("title", meta_map.get(r["id"], {}).get("title", "")).replace("|", "/")
        lines.append(f"| {batch_num} | {r['id']} | {title} | **{r['status']}** | {ref_pk} | {detail} |")

    REPORT_MD.write_text("\n".join(lines) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description="Run 53 non-card payout cases in batches of 5.")
    parser.add_argument("--batch", type=int, default=0, help="Run only batch N (1-11). Default 0 runs all.")
    args = parser.parse_args()

    cases = parse_53_non_card_cases()
    if len(cases) != 53:
        print(ctext(f"Expected 53 non-card cases, parsed {len(cases)}", RED + BOLD))
        return 1

    cfg = load_config()
    cust = cfg["customer"]
    headers = build_headers(origin=ORIGIN, org_id=ORGANISATION_ID, auth_token=AUTH_TOKEN)
    agg_headers = build_agg_headers(AGGREGATE_TOKEN, ORGANISATION_ID)
    state = load_state()

    matching_cust = next((c for c in state["customers"] if c.get("email") == cust["email"]), None)
    cust_id = int(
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

    batches = [cases[i:i + 5] for i in range(0, len(cases), 5)]
    all_results: list[dict[str, Any]] = []

    for b_idx, batch in enumerate(batches, 1):
        if args.batch and args.batch != b_idx:
            continue
        print(ctext(f"\n==================== BATCH {b_idx}/{len(batches)} ({len(batch)} cases) ====================", BOLD + CYAN))
        for case in batch:
            print(ctext(f"--> Running {case['id']}: {case['title']}", BOLD))
            try:
                res = run_single_case(case, headers=headers, agg_headers=agg_headers, cfg=cfg, cust_id=cust_id)
            except Exception as exc:
                res = {
                    "id": case["id"],
                    "title": case["title"],
                    "ref": "-",
                    "pk": None,
                    "status": "FAIL",
                    "issues": [f"Exception: {exc}"],
                }
            all_results.append(res)
            tag = (
                ctext("PASS", GREEN + BOLD) if res["status"] == "PASS"
                else ctext("FAIL", RED + BOLD) if res["status"] == "FAIL"
                else ctext("BLOCKED", YELLOW + BOLD)
            )
            print(f"[{tag}] {res['id']} | ref={res.get('ref')} pk={res.get('pk')}")
            for iss in res.get("issues", []):
                print(ctext(f"       - {iss}", YELLOW))

    if not args.batch:
        write_report(all_results, cases)
        print(ctext(f"\nReport written to: {REPORT_MD}", GREEN + BOLD))

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
