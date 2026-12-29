"""Fetch, correlate, and watch RYSE Konect logs from the staging metrics API.

Groups events by LogStreamName so concurrent executions by multiple users
never mix, parses ALL DESTINATIONS for the expected step sequence, and maps
Source Profile Process Name, Data at source, destination steps, sync responses,
and errors with color-coded terminal output.
"""

from __future__ import annotations

import argparse
import ctypes
import json
import os
import sys
import time
from pathlib import Path
from typing import Any

import requests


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


def enable_ansi_colors() -> bool:
    """Enable ANSI escape sequences on Windows terminals if supported."""
    if os.getenv("NO_COLOR"):
        return False
    if os.name == "nt":
        try:
            kernel32 = ctypes.windll.kernel32  # type: ignore[attr-defined]
            handle = kernel32.GetStdHandle(-11)  # STD_OUTPUT_HANDLE
            mode = ctypes.c_ulong()
            if kernel32.GetConsoleMode(handle, ctypes.byref(mode)):
                kernel32.SetConsoleMode(handle, mode.value | 0x0004)  # ENABLE_VIRTUAL_TERMINAL_PROCESSING
        except Exception:
            pass
    return True


load_dotenv()
USE_COLOR = enable_ansi_colors()

RESET = "\033[0m" if USE_COLOR else ""
BOLD = "\033[1m" if USE_COLOR else ""
RED = "\033[91m" if USE_COLOR else ""
GREEN = "\033[92m" if USE_COLOR else ""
YELLOW = "\033[93m" if USE_COLOR else ""
CYAN = "\033[96m" if USE_COLOR else ""
DIM = "\033[2m" if USE_COLOR else ""


def ctext(text: str, color: str) -> str:
    """Wrap text in ANSI color codes when enabled."""
    return f"{color}{text}{RESET}" if color else text


# ---------------------------------------------------------------------------
# Global Settings (override via .env / environment variables or CLI flags)
# ---------------------------------------------------------------------------
ORIGIN = (os.getenv("RYSE_BASE_URL") or os.getenv("RYSE_ORIGIN") or "https://staging.ryse.today").rstrip("/")
METRICS_ORIGIN = os.getenv("RYSE_METRICS_ORIGIN", "https://logs-scraper.vercel.app")
METRICS_AUTH_TOKEN = os.getenv("RYSE_METRICS_TOKEN", "")
POOL_ID = os.getenv("RYSE_POOL_ID", "gpool00b953")
PROJECT_PK = os.getenv("RYSE_PROJECT_PK", "1868")
LOG_GROUP = os.getenv("RYSE_LOG_GROUP", "konect")
ALL_LOG_GROUPS = ["konect", "webapi_handler", "source", "sync"]


def build_metrics_headers(
    auth_token: str = METRICS_AUTH_TOKEN,
    metrics_origin: str = METRICS_ORIGIN,
) -> dict[str, str]:
    """Build headers for the RYSE metrics LogStream endpoint."""
    return {
        "accept": "application/json",
        "accept-language": "en-US,en;q=0.7",
        "authorization": f"Bearer {auth_token}",
        "origin": metrics_origin,
        "referer": f"{metrics_origin}/",
    }


def fetch_log_events(
    *,
    origin: str = ORIGIN,
    pool_id: str = POOL_ID,
    project_pk: str = PROJECT_PK,
    log_group: str = LOG_GROUP,
    page_size: int = 500,
    time_period: str = "5m",
    max_pages: int = 10,
    headers: dict[str, str] | None = None,
) -> dict[str, Any]:
    """Call /metrics/ and follow next_token pagination so newest events are never missed."""
    url = f"{origin}/metrics/"
    req_headers = headers or build_metrics_headers()
    all_events: list[dict[str, Any]] = []
    next_token: str | None = None
    last_payload: dict[str, Any] = {}

    for _ in range(max_pages):
        params: dict[str, Any] = {
            "pool_id": pool_id,
            "project_pk": project_pk,
            "metric": "LogStream",
            "log_group": log_group,
            "page_size": page_size,
            "timePeriod": time_period,
        }
        if next_token:
            params["next_token"] = next_token

        resp = requests.get(url, params=params, headers=req_headers, timeout=30)
        resp.raise_for_status()
        log_stream = resp.json().get("LogStream", {})
        last_payload = log_stream
        all_events.extend(log_stream.get("events", []))

        next_token = log_stream.get("next_token")
        if not next_token:
            break

    last_payload["events"] = all_events
    return last_payload


def group_by_stream(events: list[dict[str, Any]]) -> dict[str, list[dict[str, Any]]]:
    """Group flat events by LogStreamName (one stream = one connector execution)."""
    grouped: dict[str, list[dict[str, Any]]] = {}
    for event in events:
        stream_name = event.get("LogStreamName") or "<unknown-stream>"
        grouped.setdefault(stream_name, []).append(event)
    return grouped


def parse_all_destinations(message: str) -> list[dict[str, Any]]:
    """Extract ordered destination steps from an 'ALL DESTINATIONS:' log line."""
    prefix = "ALL DESTINATIONS:"
    if not message.startswith(prefix):
        return []
    raw_json = message[len(prefix) :].strip()
    try:
        items = json.loads(raw_json)
    except json.JSONDecodeError:
        return []
    if not isinstance(items, list):
        return []
    steps = []
    for item in items:
        if not isinstance(item, dict):
            continue
        steps.append(
            {
                "sequence": item.get("sequence"),
                "pk": item.get("pk"),
                "parent_pk": item.get("parent_pk"),
                "name": item.get("name"),
                "request_type": item.get("request_type"),
                "endpoint": item.get("endpoint") or (item.get("extra_data") or {}).get("savedEndpoint", ""),
                "is_active": item.get("is_active"),
            }
        )
    steps.sort(key=lambda s: (s["sequence"] is None, s["sequence"] or 0))
    return steps


def summarize_stream(stream_name: str, events: list[dict[str, Any]]) -> dict[str, Any]:
    """Extract structured summary of a single LogStreamName execution."""
    summary: dict[str, Any] = {
        "stream": stream_name,
        "start_ts": events[0].get("Timestamp") if events else "",
        "end_ts": events[-1].get("Timestamp") if events else "",
        "source_process": "",
        "data_at_source": "",
        "destinations_planned": [],
        "steps_executed": [],
        "sync_endpoints": [],
        "sync_responses": [],
        "warnings": [],
        "errors": [],
        "full_text": "\n".join(e.get("CleanMessage") or e.get("Message") or "" for e in events),
    }

    for ev in events:
        msg = ev.get("CleanMessage") or ev.get("Message") or ""
        raw_msg = ev.get("Message") or ""
        ts = ev.get("Timestamp") or ""

        if raw_msg.startswith("ALL DESTINATIONS:") and not summary["destinations_planned"]:
            summary["destinations_planned"] = parse_all_destinations(raw_msg)
        elif msg.startswith("Source Profile Process Name:,"):
            summary["source_process"] = msg.split(",", 1)[1].strip()
        elif msg.startswith("Data at source,"):
            summary["data_at_source"] = msg.split(",", 1)[1].strip()
        elif msg.startswith("Destination Profile Process Name:,"):
            summary["steps_executed"].append((ts, msg.split(",", 1)[1].strip()))
        elif msg.startswith("Sync Profile Process:"):
            summary["steps_executed"].append((ts, msg.split(":", 1)[1].strip()))
        elif msg.startswith("sync endpoint,"):
            summary["sync_endpoints"].append((ts, msg.split(",", 1)[1].strip()))
        elif msg.startswith("sync response,"):
            summary["sync_responses"].append((ts, msg.split(",", 1)[1].strip()))
        elif "Conditional rule is not satisfied" in msg:
            summary["warnings"].append((ts, msg))
        elif "Traceback" in msg or "InvalidParameter" in msg or "ERROR" in msg or "Exception" in msg:
            summary["errors"].append((ts, msg))

    return summary


def matches_filters(
    summary: dict[str, Any],
    *,
    source: str = "",
    sku: str = "",
    org_id: str = "",
    user_pk: str = "",
) -> bool:
    """Check whether a stream summary matches the requested correlation filters."""
    haystack = summary["full_text"].lower()
    if source and source.lower() not in summary["source_process"].lower() and source.lower() not in haystack:
        return False
    if sku and sku.lower() not in haystack:
        return False
    if org_id and f"'{org_id}'" not in haystack and f'"{org_id}"' not in haystack and f": {org_id}" not in haystack:
        return False
    if user_pk and f"user_pk': {user_pk}" not in haystack and f'user_pk": {user_pk}' not in haystack:
        return False
    return True


def _color_for_line(line: str) -> str:
    """Choose terminal color based on log severity/outcome."""
    lower = line.lower()
    if any(tok in lower for tok in ("traceback", "error", "invalidparameter", "exception", "failed", "status 4", "status 5")):
        return RED
    if "conditional rule is not satisfied" in lower or "warning" in lower:
        return YELLOW
    if any(tok in lower for tok in ("sync response", "status 200", "status 201", "'pk':", "\"pk\":", "healthy")):
        return GREEN
    return ""


def print_stream_summary(
    summary: dict[str, Any],
    events: list[dict[str, Any]],
    *,
    log_group: str = LOG_GROUP,
    raw: bool = False,
) -> None:
    """Print a correlated LogStreamName execution to the terminal with colors."""
    print(ctext("=" * 80, CYAN))
    print(f"{ctext('Group   :', BOLD + CYAN)} {ctext(log_group, BOLD)}")
    print(f"{ctext('Stream  :', BOLD + CYAN)} {summary['stream']}")
    print(f"{ctext('Time    :', BOLD + CYAN)} {summary['start_ts']} -> {summary['end_ts']} ({len(events)} events)")
    print(f"{ctext('Source  :', BOLD + CYAN)} {ctext(summary['source_process'] or '<unknown>', BOLD)}")

    if summary["data_at_source"]:
        preview = summary["data_at_source"][:260]
        print(f"{ctext('Input   :', CYAN)} {preview}{'...' if len(summary['data_at_source']) > 260 else ''}")

    if summary["destinations_planned"]:
        print(ctext("Planned Destinations (ALL DESTINATIONS):", YELLOW))
        for dest in summary["destinations_planned"]:
            print(
                ctext(
                    f"  - pk={dest['pk']} parent={dest.get('parent_pk')} "
                    f"[{dest['request_type']}] {dest['name']} -> {dest['endpoint']}",
                    DIM,
                )
            )

    if summary["steps_executed"]:
        print(ctext("Executed Steps:", CYAN))
        for ts, step in summary["steps_executed"]:
            print(f"  [{ctext(ts, DIM)}] {ctext(step, GREEN)}")

    if summary["sync_endpoints"]:
        print(ctext("Sync Endpoints:", CYAN))
        for ts, ep in summary["sync_endpoints"]:
            print(f"  [{ctext(ts, DIM)}] {ep}")

    if summary["sync_responses"]:
        print(ctext("Sync Responses:", GREEN))
        for ts, resp in summary["sync_responses"]:
            preview = resp[:300] + ("..." if len(resp) > 300 else "")
            print(f"  [{ctext(ts, DIM)}] {ctext(preview, GREEN)}")

    if summary["warnings"]:
        print(ctext("Warnings / Skipped Conditions:", YELLOW))
        for ts, warn in summary["warnings"]:
            print(f"  [{ctext(ts, DIM)}] {ctext('! ' + warn, YELLOW)}")

    if summary["errors"]:
        print(ctext("Errors:", RED + BOLD))
        for ts, err in summary["errors"]:
            print(f"  [{ctext(ts, DIM)}] {ctext('X ' + err, RED)}")

    if raw:
        print(ctext("--- Raw Timestamped Events ---", CYAN))
        for ev in events:
            msg = ev.get("CleanMessage") or ev.get("Message") or ""
            if msg.startswith(("ALL DESTINATIONS:", "ALL_PLUGIN_SETTINGS_MASTER:")):
                msg = msg[:180] + "... (truncated)"
            color = _color_for_line(msg)
            print(f"[{ctext(ev.get('Timestamp', ''), DIM)}] {ctext(msg, color)}")


def watch_for_sku(
    sku: str,
    *,
    time_period: str = "15m",
    groups: list[str] | None = None,
    wait_seconds: float = 4.0,
    max_attempts: int = 4,
    retry_delay: float = 4.0,
    raw: bool = False,
) -> int:
    """Wait for logs to land, polling across groups until matching streams appear."""
    if wait_seconds > 0:
        time.sleep(wait_seconds)

    target_groups = groups or ALL_LOG_GROUPS
    seen_keys: set[tuple[str, str]] = set()
    print(ctext(f"\n>>> Watching logs for SKU '{sku}' across {target_groups} ...", CYAN + BOLD))

    for attempt in range(1, max_attempts + 1):
        for group in target_groups:
            try:
                log_stream = fetch_log_events(log_group=group, time_period=time_period)
            except Exception as exc:
                print(ctext(f"[{group}] Failed to fetch logs: {exc}", RED))
                continue

            events = log_stream.get("events", [])
            grouped = group_by_stream(events)
            for stream_name, stream_events in grouped.items():
                key = (group, stream_name)
                if key in seen_keys:
                    continue
                summary = summarize_stream(stream_name, stream_events)
                if matches_filters(summary, sku=sku):
                    print_stream_summary(summary, stream_events, log_group=group, raw=raw)
                    seen_keys.add(key)

        # For vouchers, async processing lands in 'source' after 'konect'; wait if not seen yet
        if seen_keys and attempt >= 2:
            break
        if attempt < max_attempts:
            time.sleep(retry_delay)

    if not seen_keys:
        print(ctext(f"No matching streams found for SKU '{sku}' after {max_attempts} attempts.", YELLOW))
    return len(seen_keys)


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Watch and correlate RYSE Konect logs by LogStreamName."
    )
    parser.add_argument("--origin", default=ORIGIN, help="RYSE base origin URL")
    parser.add_argument("--pool-id", default=POOL_ID, help="Metrics pool_id")
    parser.add_argument("--project-pk", default=PROJECT_PK, help="Metrics project_pk")
    parser.add_argument(
        "--log-group",
        nargs="+",
        default=[LOG_GROUP],
        help="One or more metrics log_groups (e.g. konect webapi_handler source sync)",
    )
    parser.add_argument(
        "--all-groups",
        action="store_true",
        help="Query all lambda log groups: konect, webapi_handler, source, sync",
    )
    parser.add_argument("--time-period", default="15m", help="Lookback window (e.g. 5m, 15m, 60m)")
    parser.add_argument("--page-size", type=int, default=500, help="Events per fetch")
    parser.add_argument("--source", default="", help="Filter by source process or keyword")
    parser.add_argument("--sku", default="", help="Filter by SKU in stream logs")
    parser.add_argument("--org-id", default="", help="Filter by organisation ID")
    parser.add_argument("--user-pk", default="", help="Filter by user_pk")
    parser.add_argument("--raw", action="store_true", help="Print all raw events in matching streams")
    parser.add_argument("--watch", action="store_true", help="Continuously poll for new streams")
    parser.add_argument("--interval", type=int, default=5, help="Poll interval in seconds for --watch")
    return parser.parse_args()


def main() -> int:
    args = parse_args()
    groups = ALL_LOG_GROUPS if args.all_groups else args.log_group
    seen_streams: set[tuple[str, str]] = set()

    while True:
        for group in groups:
            log_stream = fetch_log_events(
                origin=args.origin,
                pool_id=args.pool_id,
                project_pk=args.project_pk,
                log_group=group,
                page_size=args.page_size,
                time_period=args.time_period,
            )
            events = log_stream.get("events", [])
            grouped = group_by_stream(events)

            if not args.watch:
                print(
                    ctext(
                        f"[{group}] Fetched {len(events)} events "
                        f"(total event_count={log_stream.get('event_count')}) "
                        f"across {len(grouped)} streams.",
                        CYAN,
                    )
                )

            for stream_name, stream_events in grouped.items():
                key = (group, stream_name)
                if args.watch and key in seen_streams:
                    continue
                summary = summarize_stream(stream_name, stream_events)
                if matches_filters(
                    summary,
                    source=args.source,
                    sku=args.sku,
                    org_id=args.org_id,
                    user_pk=args.user_pk,
                ):
                    print_stream_summary(
                        summary,
                        stream_events,
                        log_group=group,
                        raw=args.raw,
                    )
                    seen_streams.add(key)

        if not args.watch:
            break
        time.sleep(args.interval)

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
