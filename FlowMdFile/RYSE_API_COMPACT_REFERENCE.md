# RYSE API Compact Reference (Low-Token AI Spec)

## 1. Architecture & Global Auth
- **Systems**: RYSE Admin (**GraniteStack**: `/admin/`, `/api/v1/`) ↔ **Konect** (`/konect/v1/connectors/sync/`, `/sl-api/process/webapi_handler/`) ↔ E-commerce (**Magento**: `/rest/{store}/V1/`).
- **Origin (Global Base URL)**: Configured via `RYSE_BASE_URL` in `.env` (or `RYSE_ORIGIN`, or `base_url` in `config.json`; fallback `https://staging.ryse.today`).
- **Env (`.env`)**: `RYSE_BASE_URL`, `RYSE_AUTH_TOKEN`, `Magento_Auth_token`, `RYSE_ORG_ID`, `RYSE_USER_PK`.
- **Headers**: `authorization: Token <JWT>` (or `Bearer <access_token>`), `organisation: <ORG_ID>` (always passed in headers), `origin: <RYSE_BASE_URL>`, `content-type: application/json`, `accept: application/json`.

---

## 2. Dynamic Options (Never Hardcode Category/Outlet IDs)
- **Outlets**: `POST /api/v1/fetch-outlets/` → `{"data":{"search":"","page_size":999,"page":1,"is_active":true},"signal":{}}`
- **Categories**: `POST /konect/v1/connectors/sync/Get-outletss-categorys/` → same body.
  - **Open Value rule**: Category containing `"open value"` (case-insensitive) is monetary → **never** applies service charge or tax (`service_charge: false`). Other categories apply service charge when `service_charge: true`.

---

## 3. Create Product / Voucher (`POST /konect/v1/connectors/sync/add-voucher-config/`)
- `outlet`, `category_name`, `subcategory_name` MUST be **JSON-encoded strings**.
- **Product (`type: "Product"`)**: `item_type: "Single Price"`, `quantity: <int>`, `is_virtual_delivery_available: false`, `eligible_properties_ids: "0"`, omit `voucher_type` and `expiry_*`.
- **Voucher (`type: "Voucher"`)**: `item_type: "Single Price"`, `voucher_type: "Digital"`, `is_virtual_delivery_available: true`, `eligible_properties_ids: ""`, `expiry_type: "No End Date"`, `expiry_variant: ""`, `expiry_days: 1`, `expiry_start_date: null`, `expiry_date: null`, omit `quantity`.

---

## 4. Customer Lookup & Creation
- **Default test customer email**: configure in `RyseWorkingScripts/config.json` (`customer.email`); cache `customer_id` per `(origin, domain, email)` so switching base URL or org never reuses another environment's `customer_id`.
- **Lookup**: `POST /sl-api/process/webapi_handler/customer-orderlist`
  - `{"data":{"page_size":20,"page":1,"user_pk":null,"search":"<email>"},"domain":"<domain>"}`
- **Create**: `POST /konect/v1/connectors/sync/create-customer/`
  - `{"pk":"","first_name":"...","last_name":"...","email":"...","phone_number":null,"search":{},"organisation_id":null,"user_pk":null,"domain":"<domain>"}`

---

## 5. Order Placement Flow (Dependencies in Sequence)
1. **Product List**: `POST /konect/v1/connectors/sync/product_get/` → `{"page":1,"page_size":20,"domain":"<domain>"}`
2. **Cart Customer Init**: `POST /konect/v1/connectors/sync/Cart_create_customer_details/` → `{"organisation":null,"customer_id":<id>,"is_complimentary":false,"domain":"<domain>"}`
3. **Cart Create**: `POST /konect/v1/connectors/sync/Cart_create_new/` → same body → returns `cart_id`.
4. **Add Item & Recipient**: `POST /konect/v1/connectors/sync/update-recpient-details/`
   - Requires `cart_id`, `customer_name`, `customer_email`, `customer_first_name`, `customer_last_name`, `cartItems.groups[0]` (`shipment_type: "digital_delivery"`, `items: [{item_id: null, sku, qty: 1, virtual_name, virtual_email, ...}]`), `billing_address`, `domain`.
5. **Confirm Customer**: `POST /konect/v1/connectors/sync/add-customer-details-copy/` → same payload as step 4.
6. **Cart Totals**: `POST /konect/v1/connectors/sync/get-cart-total/` → `{"cart_id":<id>,"customer_name":"...","customer_email":"...","customer_first_name":"...","customer_last_name":"...","domain":"<domain>"}` → returns `subtotal`, `grand_total`.
7. *(Voucher payment only)*: `coupon-get/` → `presubmit-validation-order/` → `/sl-api/process/webapi_handler/apply-voucher` → `get-cart-total/`.
8. **Place Order**: `POST /konect/v1/connectors/sync/get-payment-new/`
   - `{"amount":"<grand_total>","cartId":<id>,"cart_id":<id>,"subtotal":"<subtotal>","coupon_id":null,"grand_total":"<grand_total>","orderPayload":[{"issue_type":"standard"}],"organisation":"","payment_mode":"cash"|"card","total_amount":"<subtotal>","voucher_code":null,"customer_name":"...","customer_email":"...","voucher_amount":null,"is_complimentary":false,"complementary_code":"100 percent discount 572","complimentary_reason":null,"domain":"<domain>"}`

### 5.1 Complimentary Order Flow (Vouchers Only)
1. `POST /konect/v1/connectors/sync/Cart_create_for_complimentary_order/` → `{"organisation":null,"customer_id":null,"is_complimentary":true,"domain":"<domain>"}` → returns `cart_id`.
2. `POST /sl-api/process/webapi_handler/complimentary_order_api` → same `cartItems` + `billing_address` payload with `is_complimentary: true`, `complimentary_reason: "<reason>"`, `first_name`, `email`, `domain`.

### 5.2 Order Approval Flow
- **Standard Offline (`cash`)**:
  1. `POST /konect/v1/connectors/sync/Customer_name_and_Amount/` → get `amount_due`, `currency`, `customer_name`, `reference_id`.
  2. `POST /konect/v1/connectors/sync/approve-payment/` → approve offline payment.
- **Complimentary**:
  1. `POST /sl-api/process/webapi_handler/order-approved` → approve complimentary order (`processing`).
- `order_vouchers.py` prompts interactively after creating `cash`/`complimentary` orders, or accepts `--approve` / `--no-approve`.

---

## 6. Local Config, State, Security & Scripts (`RyseWorkingScripts/`)
- **First-Time Setup (Required after `git pull`)**:
  1. Copy `.env.example` → `.env` and fill in `RYSE_BASE_URL`, `RYSE_AUTH_TOKEN`, `Magento_Auth_token`, `RYSE_ORG_ID`, `RYSE_USER_PK`, `RYSE_METRICS_TOKEN`.
  2. Copy `RyseWorkingScripts/config.example.json` → `RyseWorkingScripts/config.json` and fill in `domain`, `customer.first_name`, `customer.last_name`, `customer.email`.
  3. `.env`, `config.json`, `created_state.json`, and `*.har` are gitignored so credentials and emails are never pushed.
  4. `config_loader.validate_runtime_config()` blocks every script from running if `.env` or `config.json` is missing, empty, or still contains template placeholders.
- `config.json` (loaded by `config_loader.py`): global settings (`base_url`, `use_existing_data`, `payment_mode`, `pay_method`, `order_count`, `domain`, `price`, `quantity`, `customer`, `complimentary_reason`, `watch_logs`).
- `created_state.json` (managed by `state_store.py`): caches `customers` (keyed by `origin` + `domain` + `email`), `products`, `vouchers`, `orders`.
- `create_products.py`: Single Price products (with & without service charge).
- `create_vouchers.py`: Single Price vouchers (with & without service charge).
- `order_vouchers.py`: Customer lookup/create + `product_get/` + offline (`cash`), `card`, & `complimentary` orders + optional approval (`--approve` / `--no-approve`).
- `run_53_cases.py`: Runs the 53 non-card cases in batches of 5 and generates `payout_53_cases_report.md`.

---

## 7. Settlement Rules & Matching API Entities (`ryse-settlement-calculations.md` ↔ `api-documentation.md`)

### Key Settlement Rules
- **Rates (workbook)**: Tax `10%` (or `0%` for no-tax monetary voucher), Ryse fee `4%` on item base price only, Gateway fee `3%` (example; Stripe exact fee) on amount collected through Ryse gateway, Expired voucher split `70%` property / `30%` Ryse.
- **Orders**:
  - Product via Ryse: `Hotel payout = Collected - item_gw_fee - ship_gw_fee - ryse_fee`, `Treasury = 0`.
  - Voucher via Ryse: `Treasury = Item(or Base) - item_gw_fee - ryse_fee` (note conflict C5 on who pays Ryse fee), `Hotel payout = Shipment - ship_gw_fee`.
  - Offline / Hotel gateway: `Collected = 0`, `Gateway fee = 0`, `Hotel payout = -ryse_fee`, `Treasury = 0`.
  - Prorated split (Sheet 1): When paid by monetary voucher + card, `Paid into Ryse gateway = Order Total - Voucher Payment`, and item/shipment collected & gateway fees are prorated by share of `Order Total`.
- **Open Contradictions / Observed Staging Bugs**:
  - **C1 / Complimentary (`Query 175`)**: Settlement sheet §3.3 requires `item_base_price = 0`, `ryse_fee = 0`, `property_payout = 0`, `treasury_amount = 0`. Current `Query 175` sets `item_base_price = base_price + service_charge` and charges `4%` `ryse_fee` (`200` on `5000`).
  - **Order status count (`orderreference.extra_data`)**: Complimentary orders store `{"count": 2, "item_count": 1}`; count checks must read `count` / `total_count` (or `item_count * 2`), not `item_count` alone.
  - **Part-voucher orders (`TC-050`)**: `orderitempayouts.item_base_price` subtracts the voucher discount (`4950` instead of `5000`) while UI adds discount back, and no `Redeemed` row is written in `voucherpayouts`.

### Matching Entities in `api-documentation.md`
| Settlement Sheet | Matching Entity (`/api/v1/entity/...`) | Key Matching Fields |
|---|---|---|
| **Sheets 1, 3, 4** (Pro-rated Item Split, Hotel/Ryse Order - Item Report) | **`Orderitempayouts`** (`/entity/orderitempayouts/`) | `item_base_price`, `item_tax`, `item_incl_tax`, `item_service_charge`, `item_service_charge_tax`, `shipment_base`, `shipment_tax`, `shipment_incl_tax`, `prorated_item_amount`, `prorated_shipment_amount`, `prorated_item_gateway_fee`, `prorated_shipment_gateway_fee`, `gateway_fee`, `ryse_fee`, `received_by_ryse`, `property_payout`, `treasury_amount`, `transaction_type`, `payout_summary_id` |
| **Sheet 2** (Voucher Ledger) | **`Voucherpayouts`** (`/entity/voucherpayouts/`) | `voucher_id`, `voucher_code`, `base_value`, `treasury_opening_balance`, `treasury_credit`, `treasury_closing_balance`, `current_balance`, `remaining_balance`, `redeemed_amount`, `redemption_date`, `expiry_amount`, `expiry_date`, `payout`, `txn_type`, `outcome`, `payment_mode`, `payout_summary_id` |
| **Payout Totals / Batches** | **`Payoutsummary`** (`/entity/payoutsummary/`) | `order_payout`, `ryse_payout`, `payout_fee`, `payout_data`, `ryse_status`, `status_id` |
| **Payout Config / Rules** | **`Payoutconfig`** (`/entity/payoutconfig/`) | `legal_name`, `payout_period` |
| **Gateway / Payment Records** | **`Payments`** (`/entity/payments/`) & **`Payinchannel`** | `amount`, `currency`, `payment_type`, `payment_status`, `payment_reference_id`, `order_ref_id` |
| **Order & Redemption Links** | **`Orderreference`** & **`Redemption`** | Order references, redemption tracking |
