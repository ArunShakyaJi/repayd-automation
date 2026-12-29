# RYSE Metrics & Konect Log-Watching Guide

This document explains how to fetch, isolate, and map `konect` execution logs from the RYSE staging metrics API so that concurrent runs by multiple users or processes never get mixed up.

---

## 1. Metrics API Endpoint

```http
GET https://staging.ryse.today/metrics/?pool_id=gpool00b953&project_pk=1868&metric=LogStream&log_group=konect&page_size=500&timePeriod=5m
```

### Query Parameters

| Parameter | Example | Description |
|---|---|---|
| `pool_id` | `gpool00b953` | Environment pool ID |
| `project_pk` | `1868` | Project primary key |
| `metric` | `LogStream` | Metric type |
| `log_group` | `konect`, `webapi_handler`, `source`, `sync` | Lambda log group to query |
| `page_size` | `500` | Max events per request |
| `timePeriod` | `5m`, `15m`, `60m` | Lookback window |

### Lambda Log Groups

| `log_group` | What Runs Here |
|---|---|
| `konect` | Main synchronous Konect connector execution |
| `webapi_handler` | WebAPI handler Lambda logs |
| `source` | All **asynchronous** flows, plus **nested kmapper calls** (when a kmapper is called inside another kmapper) |
| `sync` | Sync destination Lambda execution logs |

### Required Headers

| Header | Value |
|---|---|
| `accept` | `application/json` |
| `authorization` | `Bearer <METRICS_AUTH_TOKEN>` |
| `origin` | `https://logs-scraper.vercel.app` |
| `referer` | `https://logs-scraper.vercel.app/` |

---

## 2. Response Structure

The API returns JSON with a top-level `LogStream` object:

```json
{
  "LogStream": {
    "log_group": "konect",
    "time_range_minutes": 60,
    "event_count": 1427,
    "events": [
      {
        "Timestamp": "2026-12-26 06:20:33",
        "Message": "...",
        "CleanMessage": "...",
        "LogStreamName": "konect/gpool00b953-konect/cb63c4a65c3c43e2b1673fb6301ee0d5"
      }
    ],
    "next_token": "..."
  }
}
```

---

## 3. How to Correlate Logs Without Mixing Concurrent Runs

When multiple users or scripts hit the same endpoint at the same time, **never** match individual log lines globally by timestamp or endpoint name alone. Use this 4-step correlation model:

1. **Group by `LogStreamName`**
   - Every single connector execution gets a unique `LogStreamName` (for example `konect/gpool00b953-konect/cb63c4a65c3c43e2b1673fb6301ee0d5`).
   - All events for one API call share the exact same `LogStreamName`.

2. **Read `ALL DESTINATIONS:` at the Start of the Stream**
   - The first event in a stream starts with `ALL DESTINATIONS:[...]`, a JSON array describing every destination step configured for that connector flow:
     - `sequence`: execution order
     - `name`: destination step name
     - `endpoint`: target URL/path
     - `request_type`: HTTP method (`GET`, `POST`, etc.)
     - `pk`: destination `profile_process_pk`
     - `conditional_rule`: condition required to run

3. **Match the Exact Caller via `Source Profile Process Name:` and `Data at source,`**
   - `Source Profile Process Name:, <ConnectorName>` identifies which flow ran.
   - `Data at source, {...}` contains the incoming request payload and headers (`organisation`, `user_pk`, `sku`, `x_amzn_trace_id`, etc.). Filter on these fields (such as your unique `sku`, `user_pk`, or `organisation`) to pinpoint **your** `LogStreamName`.

4. **Track Step-by-Step Execution & Errors**
   - `Source response -> ...`: response from the source step.
   - `Destination Profile Process Name:, <StepName>` / `Sync Profile Process: <StepName>`: marks each destination step running.
   - `sync endpoint, <URL>` and `sync response, ...`: shows the exact downstream call and its response.
   - `Conditional rule is not satisfied for ...` or `Traceback`: shows skipped steps or failures.

---

## 4. Log Watcher Script (`RyseWorkingScripts/watch_logs.py`)

A dedicated script [watch_logs.py](file:///D:/Program/RepaydAutomatio/RyseWorkingScripts/watch_logs.py) fetches `LogStream`, groups events by `LogStreamName`, parses `ALL DESTINATIONS`, correlates by `--org-id`, `--user-pk`, `--sku`, or `--source`, and prints the full step sequence and responses to the terminal.

```powershell
# Inspect last 15m of konect logs filtered by organisation or SKU
python RyseWorkingScripts/watch_logs.py --time-period 15m --org-id 1201
python RyseWorkingScripts/watch_logs.py --time-period 15m --sku prod-with-sc-123456

# Live-poll every 5 seconds
python RyseWorkingScripts/watch_logs.py --time-period 5m --org-id 1201 --watch
```

---

## 5. Color-Coded Output & Automatic Post-Creation Watching

`watch_logs.py` enables ANSI terminal colors (with Windows VT100 support):
- **Green**: `HTTP 200`/`201`, `sync response`, `status: healthy`, executed steps
- **Yellow**: `Conditional rule is not satisfied`, warnings, planned destination list
- **Red**: `Traceback`, `InvalidParameter`, `ERROR`, `Exception`, `4xx`/`5xx` HTTP errors
- **Cyan / Bold**: `Group`, `Stream`, `Time`, `Source`, and section headers

Both `create_products.py` and `create_vouchers.py` call `watch_for_sku(sku, groups=["konect", "source", "sync"])` automatically after each creation, polling across multiple attempts so async `source` Lambda logs (which land ~5–12 seconds after `add-voucher-config/`) are captured alongside `konect`.

---

## 6. `ALL DESTINATIONS` Branching & `parent_pk` Tree (`add-voucher-config`)

In `ALL DESTINATIONS:[...]` for `add-voucher-config` (`source_primary_key_pk: 1068`), `sequence` is `null` and the execution order is defined by **`parent_pk`** and **`conditional_rule`**:

- **Voucher branch** (`pk=1069`, `conditional_rule`: `type == "Voucher"`):
  - `add voucher` (`pk=1069`, `rest/{store}/V1/products`) → `magento copuan data manipulate` (`pk=1113`, `parent_pk=1069`) → `Magento Rule Create` (`pk=1115`, `parent_pk=1113`) → `product entity post data` (`pk=1073`, `parent_pk=1115`) → `infinite stock` (`pk=3618`, `parent_pk=1073`, `/sl-api/process/webapi_handler/infinite-stock`).
- **Product branch** (`pk=1791`, `conditional_rule`: `type == "Product"`):
  - `add product` (`pk=1791`, `rest/{store}/V1/products`) →
    - If `item_type == "Simple"`: `product POST` (`pk=1795`, `parent_pk=1791`, `api/v1/entity/products/`)
    - If `item_type == "Multiple Variants"`: `product entity post` (`pk=1792`, `parent_pk=1791`) → `get attribute from magento` (`pk=1793`, `parent_pk=1792`) → `link attribute to product` (`pk=1794`, `parent_pk=1793`).

Any branch whose `conditional_rule` does not match logs `Conditional rule is not satisfied for <step>` (shown in **yellow** by `watch_logs.py`) and is skipped.
