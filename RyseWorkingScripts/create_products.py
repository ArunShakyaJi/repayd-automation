"""Create RYSE products (with and without service charge) via the staging API.

Based on FlowMdFile/RYSE_Product_Module_Voucher_Creation.md:
- Fetch outlets dynamically via POST /api/v1/fetch-outlets/
- Fetch categories dynamically via POST /konect/v1/connectors/sync/Get-outletss-categorys/
- Create products via POST /konect/v1/connectors/sync/add-voucher-config/
  * Without service charge: uses the org's "Open Value" category + service_charge=False
  * With service charge: uses a non-Open-Value category + service_charge=True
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

from config_loader import load_config, validate_runtime_config
from watch_logs import BOLD, CYAN, GREEN, RED, ctext, watch_for_sku


def load_dotenv() -> None:
    """Load KEY=VALUE pairs from the workspace .env file into os.environ."""
    env_path = Path(__file__).resolve().parent.parent / ".env"
    if not env_path.is_file():
        return
    for raw_line in env_path.read_text(encoding="utf-8").splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#") or "=" not in line:
            continue
        key, value = line.split("=", 1)
        os.environ.setdefault(key.strip(), value.strip().strip('"').strip("'"))


load_dotenv()
validate_runtime_config()

# ---------------------------------------------------------------------------
# Global Settings (loaded from .env / environment variables, config.json, or CLI flags)
# ---------------------------------------------------------------------------
_cfg = load_config()
ORIGIN = (
    os.getenv("RYSE_BASE_URL")
    or os.getenv("RYSE_ORIGIN")
    or str(_cfg.get("base_url") or "https://staging.ryse.today")
).rstrip("/")
ORGANISATION_ID = int(os.getenv("RYSE_ORG_ID", "1201"))
USER_PK = int(os.getenv("RYSE_USER_PK", "16"))
AUTH_TOKEN = os.getenv("RYSE_AUTH_TOKEN", "")

CREATE_ENDPOINT = f"{ORIGIN}/konect/v1/connectors/sync/add-voucher-config/"
FETCH_OUTLETS_ENDPOINT = f"{ORIGIN}/api/v1/fetch-outlets/"
FETCH_CATEGORIES_ENDPOINT = f"{ORIGIN}/konect/v1/connectors/sync/Get-outletss-categorys/"


def build_headers(
    origin: str = ORIGIN,
    org_id: int = ORGANISATION_ID,
    auth_token: str = AUTH_TOKEN,
) -> dict[str, str]:
    """Build request headers using global origin, organisation, and auth settings."""
    if not auth_token:
        raise ValueError("RYSE_AUTH_TOKEN is not set in .env, environment, or --token.")
    if auth_token.startswith(("Token ", "Bearer ")):
        auth_header = auth_token
    elif "." in auth_token:
        auth_header = f"Token {auth_token}"
    else:
        auth_header = f"Bearer {auth_token}"

    return {
        "accept": "application/json",
        "accept-language": "en-US,en;q=0.9",
        "authorization": auth_header,
        "content-type": "application/json",
        "organisation": str(org_id),
        "origin": origin,
    }
   


def _extract_items(response_json: Any) -> list[dict[str, Any]]:
    """Normalize paginated/wrapped API responses into a list of item dicts."""
    if isinstance(response_json, list):
        return [item for item in response_json if isinstance(item, dict)]
    if not isinstance(response_json, dict):
        return []
    for key in ("results", "data", "items", "categories", "outlets"):
        value = response_json.get(key)
        if isinstance(value, list):
            return [item for item in value if isinstance(item, dict)]
        if isinstance(value, dict):
            nested = _extract_items(value)
            if nested:
                return nested
    return []


def _print_api_response(label: str, url: str, resp: requests.Response) -> Any:
    """Print color-coded HTTP status and full JSON/text response for an API call."""
    print(ctext(f"\n[{label}] POST {url}", CYAN + BOLD))
    color = GREEN if 200 <= resp.status_code < 300 else RED
    print(ctext(f"HTTP {resp.status_code}", color + BOLD))
    try:
        data = resp.json()
        print(ctext(json.dumps(data, indent=2), color))
    except ValueError:
        print(ctext(resp.text, color))
        data = {"raw": resp.text}
    resp.raise_for_status()
    return data


def fetch_outlets(headers: dict[str, str]) -> list[dict[str, Any]]:
    """Fetch active outlets for the configured organisation."""
    body = {"data": {"search": "", "page_size": 999, "page": 1, "is_active": True}, "signal": {}}
    resp = requests.post(FETCH_OUTLETS_ENDPOINT, headers=headers, json=body, timeout=30)
    data = _print_api_response("Fetch Outlets", FETCH_OUTLETS_ENDPOINT, resp)
    return _extract_items(data)


def fetch_categories(headers: dict[str, str]) -> list[dict[str, Any]]:
    """Fetch active categories for the configured organisation."""
    body = {"data": {"search": "", "page_size": 999, "page": 1, "is_active": True}, "signal": {}}
    resp = requests.post(FETCH_CATEGORIES_ENDPOINT, headers=headers, json=body, timeout=30)
    data = _print_api_response("Fetch Categories", FETCH_CATEGORIES_ENDPOINT, resp)
    return _extract_items(data)


def format_outlet(outlet: dict[str, Any]) -> dict[str, Any]:
    """Convert an outlet record from fetch-outlets into add-voucher-config format."""
    pk = outlet.get("pk") or outlet.get("id")
    name = outlet.get("category_name") or outlet.get("name") or outlet.get("outlet_name") or ""
    return {"pk": pk, "category_name": name}


def format_category(category: dict[str, Any]) -> dict[str, Any]:
    """Convert a category record from Get-outletss-categorys into add-voucher-config format."""
    pk = category.get("pk") or category.get("id")
    name = category.get("name") or category.get("category_name") or ""
    return {"pk": pk, "name": name}


def resolve_categories(
    categories: list[dict[str, Any]],
) -> tuple[dict[str, Any], dict[str, Any]]:
    """Dynamically pick one Open Value category and one non-Open-Value service category."""
    open_value_cat: dict[str, Any] | None = None
    service_cat: dict[str, Any] | None = None

    for raw in categories:
        formatted = format_category(raw)
        name_lower = str(formatted["name"]).lower()
        if not formatted["pk"]:
            continue
        if "open value" in name_lower and open_value_cat is None:
            open_value_cat = formatted
        elif "open value" not in name_lower and service_cat is None:
            service_cat = formatted

    if open_value_cat is None:
        raise ValueError("Could not find an 'Open Value' category in Get-outletss-categorys/ response.")
    if service_cat is None:
        raise ValueError("Could not find a non-Open-Value service category in Get-outletss-categorys/ response.")
    return open_value_cat, service_cat


def build_product_payload(
    *,
    name: str,
    sku: str,
    price: int | float,
    quantity: int,
    outlets: list[dict[str, Any]],
    categories: list[dict[str, Any]],
    service_charge: bool,
    org_id: int = ORGANISATION_ID,
    user_pk: int = USER_PK,
    description: str = "<div>Created via Python script</div>",
    status: str = "Active",
    labels: str = "",
    url_key: str = "",
) -> dict[str, Any]:
    """Construct the add-voucher-config payload for a Single Price Product."""
    return {
        "pk": "",
        "name": name,
        "sku": sku,
        "item_type": "Single Price",
        "status": status,
        "show_on_homepage": False,
        "labels": labels,
        "outlet": json.dumps(outlets),
        "category_name": json.dumps(categories),
        "subcategory_name": "[]",
        "stock_status": "In Stock",
        "quantity": quantity,
        "price": price,
        "special_price_toggle": False,
        "service_charge": service_charge,
        "inclusion_dates": None,
        "exclusion_dates": None,
        "eligible_properties_toggle": False,
        "eligible_properties_ids": "0",
        "url_key": url_key,
        "short_description": description,
        "type": "Product",
        "is_virtual_delivery_available": False,
        "special_price": None,
        "special_price_from": None,
        "special_price_to": None,
        "eligible_properties": [],
        "eligible_properties_list": [],
        "organisation_id": org_id,
        "user_pk": user_pk,
    }


def create_product(
    headers: dict[str, str],
    payload: dict[str, Any],
    dry_run: bool = False,
) -> dict[str, Any] | None:
    """Send the product creation request (or print it in dry-run mode)."""
    if dry_run:
        print(json.dumps(payload, indent=2))
        return None

    resp = requests.post(CREATE_ENDPOINT, headers=headers, json=payload, timeout=30)
    status_color = GREEN if 200 <= resp.status_code < 300 else RED
    print(ctext(f"HTTP {resp.status_code}", status_color + BOLD))
    try:
        data = resp.json()
        print(ctext(json.dumps(data, indent=2), status_color))
    except ValueError:
        print(ctext(resp.text, status_color))
        data = {"raw": resp.text}
    resp.raise_for_status()
    return data


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Create two RYSE products: one with service charge and one without (Open Value category)."
    )
    parser.add_argument("--origin", default=ORIGIN, help="Base origin URL")
    parser.add_argument("--org-id", type=int, default=ORGANISATION_ID, help="Organisation ID")
    parser.add_argument("--user-pk", type=int, default=USER_PK, help="User PK")
    parser.add_argument("--token", default=AUTH_TOKEN, help="Auth token")
    parser.add_argument("--price", type=int, default=5000, help="Product price (default: 5000)")
    parser.add_argument("--quantity", type=int, default=100, help="Stock quantity (default: 100)")
    parser.add_argument("--dry-run", action="store_true", help="Fetch options and print payloads without creating")
    parser.add_argument("--list-options", action="store_true", help="Fetch and print outlets and categories")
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

    if args.list_options:
        print("=== Outlets ===")
        print(json.dumps(outlets_raw, indent=2))
        print("=== Categories ===")
        print(json.dumps(categories_raw, indent=2))
        return 0

    if not outlets_raw:
        print("Error: No active outlets returned by fetch-outlets/.", file=sys.stderr)
        return 1

    selected_outlets = [format_outlet(outlets_raw[0])]
    open_value_cat, service_cat = resolve_categories(categories_raw)

    suffix = int(time.time())

    # 1. Product WITH service charge (non-Open-Value category + service_charge=True)
    with_sc_payload = build_product_payload(
        name=f"Test Product With Service Charge {suffix}",
        sku=f"prod-with-sc-{suffix}",
        price=args.price,
        quantity=args.quantity,
        outlets=selected_outlets,
        categories=[service_cat],
        service_charge=True,
        org_id=args.org_id,
        user_pk=args.user_pk,
        description=f"<div>Product with service charge ({service_cat['name']})</div>",
    )

    # 2. Product WITHOUT service charge (Open Value category + service_charge=False)
    without_sc_payload = build_product_payload(
        name=f"Test Product Without Service Charge {suffix}",
        sku=f"prod-no-sc-{suffix}",
        price=args.price,
        quantity=args.quantity,
        outlets=selected_outlets,
        categories=[open_value_cat],
        service_charge=False,
        org_id=args.org_id,
        user_pk=args.user_pk,
        description=f"<div>Product without service charge ({open_value_cat['name']})</div>",
    )

    print(ctext(f"Resolved Outlet: {selected_outlets[0]}", CYAN))
    print(ctext(f"Resolved Service Category: {service_cat}", CYAN))
    print(ctext(f"Resolved Open Value Category: {open_value_cat}\n", CYAN))

    print(ctext("=== 1. Creating Product WITH Service Charge ===", BOLD + CYAN))
    create_product(headers, with_sc_payload, dry_run=args.dry_run)
    if not args.dry_run and args.watch_logs:
        watch_for_sku(
            with_sc_payload["sku"],
            groups=["konect", "source", "sync"],
            raw=args.raw_logs,
        )

    print(ctext("\n=== 2. Creating Product WITHOUT Service Charge (Open Value) ===", BOLD + CYAN))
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
