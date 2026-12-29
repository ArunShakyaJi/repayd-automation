"""Load and validate global workflow settings from RyseWorkingScripts/config.json and .env."""

from __future__ import annotations

import json
import os
import re
import sys
from pathlib import Path
from typing import Any

ROOT_DIR = Path(__file__).resolve().parent.parent
ENV_FILE = ROOT_DIR / ".env"
CONFIG_FILE = Path(__file__).resolve().parent / "config.json"

DEFAULT_CONFIG: dict[str, Any] = {
    "base_url": "",
    "use_existing_data": True,
    "payment_mode": "complimentary",
    "pay_method": "cash",
    "order_count": 1,
    "domain": "",
    "price": 5000,
    "quantity": 100,
    "customer": {
        "first_name": "",
        "last_name": "",
        "email": "",
    },
    "complimentary_reason": "Automated complimentary voucher test",
    "watch_logs": False,
}

_PLACEHOLDER_MARKERS = (
    "your-",
    "your_",
    "changeme",
    "replace",
    "example.com",
    "<",
    ">",
)


def _is_placeholder_or_empty(value: Any) -> bool:
    """Return True if value is empty or looks like an unedited template placeholder."""
    if value is None:
        return True
    s = str(value).strip()
    if not s:
        return True
    low = s.lower()
    return any(marker in low for marker in _PLACEHOLDER_MARKERS)


def _strip_json_comments(text: str) -> str:
    """Remove // line comments outside of JSON string literals."""
    pattern = re.compile(r'"(?:\\.|[^"\\])*"|//[^\n]*')
    return pattern.sub(lambda m: m.group(0) if m.group(0).startswith('"') else "", text)


def load_config() -> dict[str, Any]:
    """Read config.json (supporting // comments) and merge with DEFAULT_CONFIG."""
    cfg = dict(DEFAULT_CONFIG)
    if not CONFIG_FILE.is_file():
        return cfg
    try:
        cleaned = _strip_json_comments(CONFIG_FILE.read_text(encoding="utf-8"))
        loaded = json.loads(cleaned)
    except json.JSONDecodeError:
        return cfg
    if isinstance(loaded, dict):
        for key, val in loaded.items():
            if key == "customer" and isinstance(val, dict):
                merged_cust = dict(DEFAULT_CONFIG["customer"])
                merged_cust.update(val)
                cfg["customer"] = merged_cust
            else:
                cfg[key] = val
    return cfg


def validate_runtime_config() -> None:
    """Block script execution until .env and RyseWorkingScripts/config.json are configured."""
    if any(arg in sys.argv for arg in ("-h", "--help")):
        return

    errors: list[str] = []

    if not ENV_FILE.is_file():
        errors.append("Missing .env file (copy .env.example -> .env and fill in your values).")
    else:
        base_url = os.getenv("RYSE_BASE_URL") or os.getenv("RYSE_ORIGIN")
        if _is_placeholder_or_empty(base_url):
            errors.append(".env: RYSE_BASE_URL is empty or placeholder.")
        if _is_placeholder_or_empty(os.getenv("RYSE_AUTH_TOKEN")):
            errors.append(".env: RYSE_AUTH_TOKEN is empty or placeholder.")
        if _is_placeholder_or_empty(os.getenv("RYSE_ORG_ID")):
            errors.append(".env: RYSE_ORG_ID is empty or placeholder.")

    if not CONFIG_FILE.is_file():
        errors.append(
            "Missing RyseWorkingScripts/config.json (copy config.example.json -> config.json and fill in your values)."
        )
    else:
        cfg = load_config()
        if _is_placeholder_or_empty(cfg.get("domain")):
            errors.append("config.json: 'domain' is empty or placeholder.")
        cust = cfg.get("customer") or {}
        for field in ("first_name", "last_name", "email"):
            if _is_placeholder_or_empty(cust.get(field)):
                errors.append(f"config.json: 'customer.{field}' is empty or placeholder.")
        email = str(cust.get("email") or "").strip()
        if email and ("@" not in email or "." not in email.split("@")[-1]):
            errors.append("config.json: 'customer.email' must be a valid email address.")

    if errors:
        msg = (
            "\n[CONFIG ERROR] Setup incomplete. Refusing to run scripts:\n  - "
            + "\n  - ".join(errors)
            + "\n\nPlease configure .env (from .env.example) and RyseWorkingScripts/config.json "
              "(from RyseWorkingScripts/config.example.json) first.\n"
        )
        raise SystemExit(msg)
