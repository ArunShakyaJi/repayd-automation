"""Persist created RYSE entities (customers, products, vouchers, orders) locally.

Stores IDs and SKUs in RyseWorkingScripts/created_state.json so scripts and
follow-up runs can reuse existing records without re-creating them.
"""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

STATE_FILE = Path(__file__).resolve().parent / "created_state.json"

DEFAULT_STATE: dict[str, Any] = {
    "customers": [],
    "products": [],
    "vouchers": [],
    "orders": [],
}


def load_state() -> dict[str, Any]:
    """Load persisted state from created_state.json."""
    if not STATE_FILE.is_file():
        return {k: list(v) for k, v in DEFAULT_STATE.items()}
    try:
        data = json.loads(STATE_FILE.read_text(encoding="utf-8"))
    except json.JSONDecodeError:
        return {k: list(v) for k, v in DEFAULT_STATE.items()}
    for key in DEFAULT_STATE:
        data.setdefault(key, [])
    return data


def save_state(state: dict[str, Any]) -> None:
    """Write state to created_state.json."""
    STATE_FILE.write_text(json.dumps(state, indent=2), encoding="utf-8")


def record_item(section: str, item: dict[str, Any]) -> None:
    """Append a created record under 'customers', 'products', 'vouchers', or 'orders'."""
    state = load_state()
    state.setdefault(section, []).append(item)
    save_state(state)
