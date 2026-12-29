"""Create RYSE Single Price vouchers (with and without service charge) via the staging API.

Based on FlowMdFile/RYSE_Product_Module_Voucher_Creation.md (Sections 1 & 3.5):
- Reuses dynamic outlet/category resolution and header builder from create_products.py
- Sends type="Voucher", voucher_type="Digital", is_virtual_delivery_available=True,
  eligible_properties_ids="", expiry fields, and omits quantity
- Automatically watches konect/source/sync logs per created SKU with colorized output
"""

from __future__ import annotations

import argparse
import json
import sys
import time
from pathlib import Path
from typing import Any

if str(Path(__file__).resolve().parent) not in sys.path:
    sys.path.insert(0, str(Path(__file__).resolve().parent))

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
from watch_logs import BOLD, CYAN, ctext, watch_for_sku


def build_voucher_payload(
    *,
    name: str,
    sku: str,
    price: int | float,
    outlets: list[dict[str, Any]],
    categories: list[dict[str, Any]],
    service_charge: bool,
    org_id: int = ORGANISATION_ID,
    user_pk: int = USER_PK,
    description: str = "<div>Voucher created via Python script</div>",
    status: str = "Active",
    labels: str = "",
    url_key: str = "",
    voucher_type: str = "Digital",
    expiry_type: str = "No End Date",
) -> dict[str, Any]:
    """Construct the add-voucher-config payload for a Single Price Voucher."""
    return {
        "pk": "",
        "name": name,
        "sku": sku,
        "item_type": "Single Price",
        "status": status,
        "labels": labels,
        "show_on_homepage": False,
        "outlet": json.dumps(outlets),
        "category_name": json.dumps(categories),
        "subcategory_name": "[]",
        "stock_status": "In Stock",
        "price": price,
        "special_price_toggle": False,
        "service_charge": service_charge,
        "eligible_properties_toggle": False,
        "eligible_properties_ids": "",
        "voucher_type": voucher_type,
        "inclusion_dates": None,
        "exclusion_dates": None,
        "expiry_type": expiry_type,
        "url_key": url_key,
        "short_description": description,
        "is_virtual_delivery_available": True,
        "type": "Voucher",
        "special_price": None,
        "special_price_from": None,
        "special_price_to": None,
        "eligible_properties": [],
        "expiry_variant": "",
        "expiry_days": 1,
        "expiry_start_date": None,
        "expiry_date": None,
        "eligible_properties_list": [],
        "organisation_id": org_id,
        "user_pk": user_pk,
    }


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Create two RYSE Single Price vouchers: one with service charge and one without (Open Value)."
    )
    parser.add_argument("--origin", default=ORIGIN, help="Base origin URL")
    parser.add_argument("--org-id", type=int, default=ORGANISATION_ID, help="Organisation ID")
    parser.add_argument("--user-pk", type=int, default=USER_PK, help="User PK")
    parser.add_argument("--token", default=AUTH_TOKEN, help="Auth token")
    parser.add_argument("--price", type=int, default=5000, help="Voucher price (default: 5000)")
    parser.add_argument("--dry-run", action="store_true", help="Fetch options and print payloads without creating")
    parser.add_argument("--watch-logs", action="store_true", help="Optionally watch konect/source logs after creation")
    parser.add_argument("--raw-logs", action="store_true", help="Print raw timestamped events when --watch-logs is set")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    headers = build_headers(
        origin=args.origin,
        org_id=args.org_id,
        auth_token=args.token,
    )

    outlets_raw = fetch_outlets(headers)
    categories_raw = fetch_categories(headers)

    if not outlets_raw:
        print("Error: No active outlets returned by fetch-outlets/.", file=sys.stderr)
        return 1

    selected_outlets = [format_outlet(outlets_raw[0])]
    open_value_cat, service_cat = resolve_categories(categories_raw)

    suffix = int(time.time())

    # 1. Voucher WITH service charge (non-Open-Value category + service_charge=True)
    with_sc_payload = build_voucher_payload(
        name=f"Test Voucher With Service Charge {suffix}",
        sku=f"voucher-with-sc-{suffix}",
        price=args.price,
        outlets=selected_outlets,
        categories=[service_cat],
        service_charge=True,
        org_id=args.org_id,
        user_pk=args.user_pk,
        description=f"<div>Voucher with service charge ({service_cat['name']})</div>",
    )

    # 2. Voucher WITHOUT service charge (Open Value category + service_charge=False)
    without_sc_payload = build_voucher_payload(
        name=f"Test Voucher Without Service Charge {suffix}",
        sku=f"voucher-no-sc-{suffix}",
        price=args.price,
        outlets=selected_outlets,
        categories=[open_value_cat],
        service_charge=False,
        org_id=args.org_id,
        user_pk=args.user_pk,
        description=f"<div>Voucher without service charge ({open_value_cat['name']})</div>",
    )

    print(ctext(f"Resolved Outlet: {selected_outlets[0]}", CYAN))
    print(ctext(f"Resolved Service Category: {service_cat}", CYAN))
    print(ctext(f"Resolved Open Value Category: {open_value_cat}\n", CYAN))

    print(ctext("=== 1. Creating Voucher WITH Service Charge ===", BOLD + CYAN))
    create_product(headers, with_sc_payload, dry_run=args.dry_run)
    if not args.dry_run and args.watch_logs:
        watch_for_sku(
            with_sc_payload["sku"],
            groups=["konect", "source", "sync"],
            raw=args.raw_logs,
        )

    print(ctext("\n=== 2. Creating Voucher WITHOUT Service Charge (Open Value) ===", BOLD + CYAN))
    create_product(headers, without_sc_payload, dry_run=args.dry_run)
    if not args.dry_run and args.watch_logs:
        watch_for_sku(
            without_sc_payload["sku"],
            groups=["konect", "source", "sync"],
            raw=args.raw_logs,
        )

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
