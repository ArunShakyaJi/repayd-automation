# Ryse payout testing guide for an AI agent

Use this guide to place a test order on staging, find what it wrote to the payout tables, and report which field is wrong.

**Where this comes from.** The APIs, waits and rules are from the project owner (26 December 2026). Table columns are from the [API documentation](../api-reference/api-documentation.md). None of these calls has been run by the author of this guide. Anything marked **Unconfirmed** is an inference: check it before relying on it.

| Read next | For |
|---|---|
| [how-payouts-should-work.md](../settlement/how-payouts-should-work.md) | All payout rules, and open decisions Q1 to Q11 |
| [payout-test-cases.md](../settlement/payout-test-cases.md) | 137 test cases with expected amounts |
| [payout-source-files.md](../settlement/payout-source-files.md) | The original documents and earlier staging results |

## 1. Rules you must follow

1. **Never change query 175.** Read it with GET only. Never send it a PUT, PATCH or DELETE.
2. **Query 337 is the only query you may change.** Use it to check data.
3. **Put only `SELECT` statements in query 337.** Never `INSERT`, `UPDATE`, `DELETE`, `ALTER`, `DROP` or `TRUNCATE`.
4. **Staging only.** The host is `staging.ryse.today`. Never run these calls against production.
5. **Place, approve or pay for an order only when the person has asked for that test.** These calls change data.
6. **Do not change SQL, APIs, workflows or records to fix a problem.** Report the fix; the person makes it.
7. **Never write a token, cookie, voucher code, customer name or email** into a file, log or report.
8. **Do not guess.** If a value or rule is missing, say so and name what you need.
9. **Use decimal arithmetic**, never floating point, for money.

## 2. The system in one minute

1. An order is placed in Magento.
2. Magento gives it an `increment_id`, such as `NHP-4IZE-607520`. Ryse calls the same value `reference_id`.
3. The order syncs to Ryse after a few seconds.
4. Ryse gets the order from Magento and loops over its items.
5. For each item, Ryse builds a set of values (section 7) and passes it to **query 175**.
6. **Query 175 does the payout calculation** and produces the values for `orderitempayouts` and `voucherpayouts`. Most calculation faults will be found here.
7. You read those tables through **query 337** and compare them with the expected values.

| Name | Meaning |
|---|---|
| `increment_id` = `reference_id` | The order number people see |
| `orderref_pk` = `orders_id` | Ryse's internal ID for the order. The key mapping fills both from the same value |
| `item_id` = `order_item_id` | Magento's ID for one order item. In 337 it is compared as text: `'19740'` |
| `organisation_id` | The hotel. The examples use 1193 and 1201 |
| `orderitempayouts` | One row per order item: money collected, fees, payout |
| `voucherpayouts` | Voucher ledger: one row per event (issued, redeemed, expired and so on) |

## 3. Access

Get these from the person at the start and keep them in environment variables. Tokens expire, so ask for a new one if you get a 401.

| Variable | Used for |
|---|---|
| `MAGENTO_TOKEN` | Magento REST, sent as `Authorization: Bearer` |
| `AGGREGATE_TOKEN` | Queries 175 and 337, sent as `Authorization: Bearer` |
| `ADMIN_JWT` | Admin and approval APIs, sent as `Authorization: Token`, not `Bearer` |
| `CLIENT_ID` | `client` header on admin and approval APIs |
| `ORG_ID` | `organisation` header and body fields |

The original requests also carried cookies and browser headers (`origin`, `referer`, `sec-*`, `user-agent`). They are left out here. **Unconfirmed:** whether the server needs any of them. If a call fails without them, ask the person.

Set these once. The later examples use them:

```bash
BASE=https://staging.ryse.today
ADMIN=(-H "authorization: Token $ADMIN_JWT" -H "client: $CLIENT_ID" -H "organisation: $ORG_ID"
       -H "accept: application/json" -H "content-type: application/json" -H "disable-log: true")
AGG=(-H "authorization: Bearer $AGGREGATE_TOKEN" -H "accept: application/json" -H "content-type: application/json")
```

`disable-log: true` was in the original requests. **Unconfirmed:** it may stop the call from appearing in the logs. If you need to trace a call in the logs, ask whether it can be left out.

## 4. Which call does what

| # | Call | Purpose | Effect |
|---|---|---|---|
| A | `GET /rest/V1/orders` | Get an order from Magento | Read only |
| B | `POST /api/v1/fetch_orders/` | List Ryse orders, newest first | Read only |
| C | `GET /aggregate/v2/queries/175/` | Read the payout calculation | Read only |
| D | `PUT /aggregate/v2/queries/337/` | Save your checking query | **Changes query 337** |
| E | `POST /aggregate/v2/queries/execute/337/` | Run it | Read only, if 337 holds a `SELECT` |
| F | `POST /konect/v1/connectors/sync/Order_Details/` | Get a complimentary order before approval | Appears to be a read (**Unconfirmed**) |
| G | `POST /sl-api/process/webapi_handler/order-approved` | Approve a complimentary order | **Changes the order** |
| H | `POST /konect/v1/connectors/sync/Customer_name_and_Amount/` | Get a standard order before approval | Appears to be a read (**Unconfirmed**) |
| I | `POST /konect/v1/connectors/sync/approve-payment/` | Approve payment of a standard order | **Changes the order** |

## 5. Test procedure

1. **Choose a case** from the test case file and note its data and expected result.
2. **Place the order**, if the person asked for this test. The call `get-payment-new` returns the `increment_id`. Its URL and payload have not been supplied, so ask for them or have the person place the order.
3. **Wait 2 seconds**, then call `fetch_orders` (B). Find the row whose `reference_id` equals the `increment_id`. If it is missing, wait and try a few more times, then report a sync failure.
4. **Approve it, if needed.** Wait until **10 seconds** after the order was placed, so that it has synced.
   - Complimentary order: F, then G.
   - Standard order paid offline: H, then I.
5. **Get the Magento order** (A). Note each item's `item_id`, price, discount, tax, service charge and delivery.
6. **Query the payout rows** (D, then E), using each `item_id`.
7. **Calculate the expected values** (section 8).
8. **Compare every field** (section 9) and report (section 11).

**Paying with a voucher:** the recipient email of the voucher must be the same as the email on the cart where it is used. If not, the code is not applied. Use one test email for both orders. A refusal for a different email is expected, not a fault.

## 6. The calls

### A. Get an order from Magento

```bash
curl -sG "$BASE/rest/V1/orders" \
  -H "Accept: application/json" -H "Authorization: Bearer $MAGENTO_TOKEN" \
  --data-urlencode 'searchCriteria[filter_groups][0][filters][0][field]=increment_id' \
  --data-urlencode "searchCriteria[filter_groups][0][filters][0][value]=$INCREMENT_ID" \
  --data-urlencode 'searchCriteria[filter_groups][0][filters][0][conditionType]=eq'
```

### B. List orders in Ryse, newest first

```bash
curl -s "$BASE/api/v1/fetch_orders/" "${ADMIN[@]}" \
  --data '{"data":{"organisation_id":'"$ORG_ID"',"page":1,"page_size":100,"user_pk":<USER_PK>}}'
```

The original request also sent fields left over from an approval form (`pk`, `customer_name`, `payment_method`, `reference_id`, `keys`, `authentication_code`, `date_of_payment`, `comments`, `amount_due`) and `status: "healthy"`, `version: "10.57.0"`. **Unconfirmed:** that the shorter body above is enough.

### C. Read query 175

```bash
curl -s "$BASE/aggregate/v2/queries/175/" "${AGG[@]}"
```

This is the 337 save call with GET instead of PUT, as the person described. Save the SQL you get in this folder as `query-175.md`. **Not done yet:** the SQL is still missing from this project.

### D. Save a checking query in 337

The body must be complete, not just the SQL. Write the SQL to `check.sql` and let `jq` do the quoting:

```bash
jq -n --rawfile sql check.sql '{
  title: "Testing", query: $sql, is_layout_present: false,
  extra_data: {
    filters: [{name:"is_active", type:"select", label:"Status", value:"true",
      options:[{label:"Active",value:"true"},{label:"Inactive",value:"false"}],
      labelKey:"label", valueKey:"value"}],
    columns: [{id:"id", Header:"Name", disableSortBy:false}],
    isTenant: true, isCustomAPI: true}}' > body.json
curl -s -X PUT "$BASE/aggregate/v2/queries/337/" "${AGG[@]}" --data @body.json
```

Query 337 is shared. If someone else saves it between your D and E, you will run their SQL. Always check that the result has the columns and item you asked for.

### E. Run query 337

```bash
curl -s "$BASE/aggregate/v2/queries/execute/337/" "${AGG[@]}" \
  -H "organisation: $ORG_ID" --data '{"data":{"organisation":'"$ORG_ID"'}}'
```

You can put changing values in `data`, or write them into the SQL. How the SQL refers to a value in `data` was not supplied, so write values into the SQL for now.

**Check the hotel ID.** In the supplied example the SQL filters on `organisation_id = 1193`, but the run call sends 1201. Use the ID of the hotel that owns the order. The wrong one can return no rows, which looks like a missing payout.

### F and G. Approve a complimentary order

```bash
curl -s "$BASE/konect/v1/connectors/sync/Order_Details/" "${ADMIN[@]}" --data '{"data":{
  "pk":"<REFERENCE_ID>","id":"<REFERENCE_ID>","reference_id":"<REFERENCE_ID>",
  "status":"Pending","page":1,"page_size":10,"user_pk":<USER_PK>}}'

curl -s "$BASE/sl-api/process/webapi_handler/order-approved" "${ADMIN[@]}" --data '{"data":{
  "reference_id":"<REFERENCE_ID>","organisation_id":"<ORG_ID>","item_store_id":"<STORE_ID>",
  "amount":"0","decision":"approve","comment":"<COMMENT>"}}'
```

The example used `item_store_id` 960. **Unconfirmed:** that it comes from the F response. The value of `decision` for a rejection was not supplied.

### H and I. Approve a standard order

H needs the order's details, which come from its order reference (the `fetch_orders` row):

```bash
curl -s "$BASE/konect/v1/connectors/sync/Customer_name_and_Amount/" "${ADMIN[@]}" --data '{"data":{
  "pk":"<REFERENCE_ID>","id":"<REFERENCE_ID>","reference_id":"<REFERENCE_ID>",
  "status":"Pending Payment","order_status":"Pending Payment","order_type":"Standard",
  "order_date":"26 Dec 2026","order_time":"04:23 PM","date_order":null,"created_at":"27-12-2026 12:23 AM",
  "customer_name":"<NAME>","customer_email":"<EMAIL>","currency":"SGD",
  "order_gross":"SGD 100.00","item_total":"SGD 100.00","item_tax":"SGD 0.00","tax":0,
  "shipment_fees":"SGD 0.00","shipment_tax":"SGD 0.00","service_charge":"SGD 0.00","total_tax":"SGD 0.00",
  "payment_mode":null,"invoice":null,"user_pk":<USER_PK>}}'

curl -s "$BASE/konect/v1/connectors/sync/approve-payment/" "${ADMIN[@]}" --data '{
  "pk":<ORDER_PK>,"id":"","reference_id":"<REFERENCE_ID>","customer_name":"<NAME>",
  "payment_method":"Cheque/Check","keys":"GBP 100","amount_due":100,
  "authentication_code":"<BANK_REFERENCE>","date_of_payment":"2026-12-31",
  "comments":"<COMMENT>","organisation_id":<ORG_ID>,"user_pk":<USER_PK>}'
```

- In H, `pk` is the order number. In I, `pk` is a number (14416 in the example).
- The body of I is **not** wrapped in `data`. The others are.
- Dates and amounts above are examples. Use the values of your order.

**Check in the supplied examples.** For the same order:
- The currency is `SGD` in H but `GBP` in I. Confirm which the hotel uses before trusting any amount.
- The payment date is five days after the order date. Orders count in the payout week of their payment date, so this moves the payout to another week.
- `order_time` is 4:23 PM on 26 December and `created_at` is 12:23 AM on 27 December, 8 hours apart. Near midnight on Sunday, this could put an order in the wrong week.

## 7. What query 175 receives

**How a mapping works.** Each key is filled from the item being looped over: `"sku": {"source": "sku"}` means "take `sku` from the item". Dots go deeper into the object. `is_equation: true` means `source` is an expression, and `variables` says where its inputs come from. A plain value such as `0` or `null` is sent as it is. `secondary_payload` holds values for the whole order.

The keys inside `data` are the ones the person says go to query 175. The keys outside `data` look like inputs for issuing the voucher (**Unconfirmed**).

### Keys that matter for the calculation

| Key | Filled from | Should mean | Likely column |
|---|---|---|---|
| `item_id` | `item_id` | Magento item | `order_item_id` |
| `qty` | `qty_ordered` | Units | none |
| `base_price` | `base_price` | Price before discount | used for `item_base_price` |
| `discount_amount` | `discount_amount` | Promo discount | used for `item_base_price` |
| `service_charge` | `extension_attribut.mageworx_fee_total` | Service charge | `item_service_charge` |
| `item_tax` | `extension_attribut.mageworx_tax_amount` + `tax_amount` | Tax on item and on service charge | `item_tax` |
| `shipping_fee` | `extension_attribut.item_shipping_cost` | Delivery | `shipment_base` |
| `shipment_tax` | `extension_attribut.shipment_tax` | Tax on delivery | `shipment_tax` |
| `order_gross` | `secondary_payload.order_gross` | Total of the order | `order_gross` |
| `payment_by_monetary_voucher` | `base_discount_amount` | Amount paid by voucher | used for `received_by_ryse` |
| `paid_by_voucher` | `paid_by_voucher` | Voucher payment marker or amount | not known |
| `payment_received_by_hotel` | `secondary_payload.offline_pay` | Amount paid offline | not known |
| `is_offline`, `order_type` | `secondary_payload` | How the order is paid | `payment_mode` in the ledger |
| `gate_fee` | fixed `0` | Gateway fee | `gateway_fee` |
| `received_by_ryse`, `property_payout`, `treasury_amount` | fixed `null` | Results, so query 175 must work them out | same names |

"Likely column" is matched by name and meaning. Reading query 175 will confirm it.

### Points to check first

These are leads, not proven causes. Query 175 is needed to confirm them.

**1. A discount may be counted as a voucher payment.** `payment_by_monetary_voucher` is filled from `base_discount_amount`, while `discount_amount` is also passed. If the query takes one off the price and the other off the money collected, the same amount is removed twice. Four results in the test workbook match this exactly:

| Case | Price | Discount or voucher | Item base shown | Item total shown | Collected shown | Item total − same amount again |
|---|---|---|---|---|---|---|
| TC-019, promo | 100 | 20 promo | 80 | 80 | 60 | 80 − 20 = 60 |
| TC-049, voucher + card | 100 + 10 tax | 50 voucher | 50 | 60 | 10 | 60 − 50 = 10 |
| TC-052, voucher + card | 100 | 96 voucher | 4 | 4 | −92 | 4 − 96 = −92 |
| TC-054, voucher + card | 100 | 30 voucher | 70 | 70 | 40 | 70 − 30 = 40 |

The correct rule: a **promo** lowers the item base and is not a payment. A **voucher payment** is a payment and does not lower the item base. To confirm, compare `discount_amount`, `base_discount_amount` and `paid_by_voucher` on a promo order and on a voucher order in Magento. TC-053 (two items) does not follow this pattern: nothing was taken off, so check it separately.

**2. Two spellings of the same prefix.** Six different paths start with `extension_attribut.` and others with `extension_attributes.`. The first may be a deliberate copy made earlier in the flow. If it is a typing mistake, service charge, its tax, delivery, delivery tax, the voucher marker and the gifting note would come through empty. Check that these values reach the query.

**3. Service charge can be read from two places.** `service_charge` uses `extension_attribut.mageworx_fee_total`, and `mageworx_fee_total` uses the item's top level. Check that both are the same and that only one is added.

**4. Tax on the service charge.** Earlier results left it out of the payout row (TC-005, TC-007, TC-016, TC-018). The mapping now adds it. Re-test, and check that query 175 does not add it a second time.

**5. `voucher_details` is only true or false.** It uses the same test as `voucher_exists`, so the query does not get the voucher's face value or dates from it. `voucher_value` and `is_complimentary` are outside `data`. Check where query 175 gets them.

**6. Quantity.** The payout rules need one row per unit. Check how the query uses `qty` when it is more than 1, and whether discount, tax and service charge are per unit or per line.

**7. Single-use vouchers.** `usage_limit` is 0 when `is_multi_use` is 1, and 1 in every other case, so Magento does send a multi-use setting. The 23 December review says no single-use setting exists. Check what `is_multi_use` holds for the voucher in TC-033.

**8. Spelling of keys.** `is_offlline`, `is_complementory_order` and `extension_attribut` are copied exactly as supplied. Do not correct them in a request.

### Full mapping, as supplied

```json
{
  "data": {
    "qty": {
      "source": "qty_ordered"
    },
    "sku": {
      "source": "sku"
    },
    "item_id": {
      "source": "item_id"
    },
    "gate_fee": 0,
    "item_tax": {
      "source": "float(mta) + float(ta)",
      "variables": {
        "ta": "tax_amount",
        "mta": "extension_attribut.mageworx_tax_amount"
      },
      "is_equation": true
    },
    "is_active": true,
    "item_type": {
      "source": "extension_attribut.is_voucher_item"
    },
    "orders_id": {
      "source": "secondary_payload.orderref_pk"
    },
    "base_price": {
      "source": "base_price"
    },
    "extra_data": {},
    "is_offline": {
      "source": "secondary_payload.is_offlline"
    },
    "order_type": {
      "source": "secondary_payload.order_type"
    },
    "payment_id": null,
    "order_gross": {
      "source": "secondary_payload.order_gross"
    },
    "orderref_pk": {
      "source": "secondary_payload.orderref_pk"
    },
    "reference_id": {
      "source": "secondary_payload.reference_id"
    },
    "shipment_tax": {
      "source": "extension_attribut.shipment_tax"
    },
    "shipping_fee": {
      "source": "extension_attribut.item_shipping_cost"
    },
    "customer_name": {
      "source": "secondary_payload.customer_name"
    },
    "customer_email": {
      "source": "secondary_payload.customer_email"
    },
    "service_charge": {
      "source": "extension_attribut.mageworx_fee_total"
    },
    "voucher_exists": {
      "source": "True if d not in [None, '', 'None', {}] else False",
      "variables": {
        "d": "extension_attributes.voucher_details"
      },
      "is_equation": true
    },
    "discount_amount": {
      "source": "discount_amount"
    },
    "organisation_id": {
      "source": "secondary_payload.organisation_id"
    },
    "paid_by_voucher": {
      "source": "paid_by_voucher"
    },
    "property_payout": null,
    "treasury_amount": null,
    "voucher_details": {
      "source": "True if a not in [None, '', 'None', {}] else False",
      "variables": {
        "a": "extension_attributes.voucher_details"
      },
      "is_equation": true
    },
    "received_by_ryse": null,
    "payout_summary_id": null,
    "mageworx_fee_total": {
      "source": "mageworx_fee_total"
    },
    "base_price_incl_tax": {
      "source": "base_price_incl_tax"
    },
    "payment_received_by_hotel": {
      "source": "secondary_payload.offline_pay"
    },
    "payment_by_monetary_voucher": {
      "source": "base_discount_amount"
    }
  },
  "price": {
    "source": "price"
  },
  "category": {
    "source": "extension_attributes.category_names"
  },
  "gate_fee": 0,
  "flow_name": "Voucher Issued",
  "start_date": {
    "source": "extension_attributes.voucher_details.start_date"
  },
  "description": {
    "source": "next((x.get('value') for x in eval(c) if x.get('attribute_code') == 'short_description'), None)",
    "variables": {
      "c": "custom_attributes"
    },
    "is_equation": true
  },
  "expiry_date": {
    "source": "extension_attributes.voucher_details.expiry_date"
  },
  "expiry_days": {
    "source": "extension_attributes.voucher_details.expiry_days"
  },
  "expiry_type": {
    "source": "extension_attributes.voucher_details.expiry_type"
  },
  "is_monetary": {
    "source": "next((x.get('value') for x in eval(c) if x.get('attribute_code') == 'monetary'), None)",
    "variables": {
      "c": "custom_attributes"
    },
    "is_equation": true
  },
  "is_offlline": {
    "source": "secondary_payload.is_offlline"
  },
  "usage_limit": {
    "source": "0 if m in [1,'1'] else 1",
    "variables": {
      "m": "extension_attributes.voucher_details.is_multi_use"
    },
    "is_equation": true
  },
  "channel_uuid": {
    "source": "secondary_payload.channel_uuid"
  },
  "gifting_note": {
    "source": "extension_attribut.additional_data_parsed.item_gifting_note"
  },
  "outcome_name": "No Treasury",
  "payment_type": {
    "source": "secondary_payload.payment_type"
  },
  "product_name": {
    "source": "name"
  },
  "variant_name": {
    "source": "extension_attributes.variant_name"
  },
  "product_image": {
    "source": "media_gallery_entries[0].file"
  },
  "voucher_value": {
    "source": "extension_attributes.voucher_details.value"
  },
  "additional_data": {
    "source": "additional_data"
  },
  "repayd_currency": {
    "source": "secondary_payload.repayd_currency"
  },
  "is_complimentary": {
    "source": "secondary_payload.is_complementory_order"
  },
  "service_item_tax": {
    "source": "extension_attribut.mageworx_tax_amount"
  },
  "item_service_charge": {
    "source": "extension_attribut.mageworx_fee_total"
  },
  "from_date_of_purchase": {
    "source": "extension_attributes.voucher_details.from_date_of_purchase"
  }
}
```

## 8. Work out the expected values

The rules in short. The [rules document](../settlement/how-payouts-should-work.md) has the details and examples.

- **Item base** = price after promo + service charge. The service charge is worked out on the price before promo.
- **Item gross** = item base + tax + delivery + tax on delivery.
- **Collected** = card money, shared between items by item gross. Offline: 0.
- **Gateway fee** = 3.5% × card money + 0.10 once per order, shared the same way. **Staging charges 1.9% + 0.10** (Q1). Compare against both, and do not report the rate itself as a new fault.
- **Ryse fee** = 4% × item base, for the part not paid by voucher only.
- **Product:** hotel payout = collected − gateway share − Ryse fee.
- **Voucher sold by card:** the same sum goes to treasury, and hotel payout is 0.
- **Offline:** hotel payout = −Ryse fee, once only.
- **Complimentary:** fee, treasury and payout are 0.
- **Voucher used to pay:** it gets its own Redeemed row = amount used ÷ face value × original treasury.
- **Expiry:** 30% of the treasury left to Ryse, the rest to the hotel.
- **Refund:** the hotel bears the gateway fee, and the Ryse fee is returned.
- **Rounding:** 2 decimals, half up, at each step.

This code has been run and its checks pass:

```python
from decimal import Decimal as D, ROUND_HALF_UP

def q(x): return D(x).quantize(D("0.01"), ROUND_HALF_UP)

def shares(total, weights):
    """Split by value. The last row takes the leftover penny (Q5, assumed)."""
    first = [q(total * w / sum(weights)) for w in weights[:-1]]
    return first + [total - sum(first)]

def expected(items, voucher="0", offline=False, gateway_rate="0.035"):
    """items: one dict per unit: base, tax, ship (delivery incl. its tax).
    base = price after discount + service charge. A promo reduces base.
    A voucher used to pay is NOT a discount: it never reduces base."""
    voucher, rate = D(voucher), D(gateway_rate)
    gross = [D(i["base"]) + D(i["tax"]) + D(i["ship"]) for i in items]
    total = sum(gross)
    card = D(0) if offline else total - voucher
    gateway = q(card * rate + D("0.10")) if card > 0 else D(0)
    collected = shares(card, gross)
    gateway_shares = shares(gateway, gross)
    rows = []
    for i, c, g in zip(items, collected, gateway_shares):
        fee = q(D("0.04") * D(i["base"]) * (total - voucher) / total)  # Q2, assumed
        rows.append({"collected": c, "gateway": g, "ryse_fee": fee, "net": c - g - fee})
    return rows  # net = hotel payout for a product, treasury for a voucher sold by card

def redemption(amount, face_value, original_treasury, treasury_left, balance_left):
    if D(amount) > D(balance_left): raise ValueError("refused: more than the balance")
    if D(amount) == D(balance_left): return D(treasury_left)  # last one takes the rest
    return q(D(amount) / D(face_value) * D(original_treasury))

def expiry(treasury_left):
    ryse = q(D(treasury_left) * D("0.30"))
    return {"hotel": D(treasury_left) - ryse, "ryse": ryse}

# Self-check
product = {"base": "100", "tax": "10", "ship": "11"}
assert expected([product])[0]["net"] == D("112.66")
assert expected([product], gateway_rate="0.019")[0]["net"] == D("114.60")
assert expected([product], voucher="50")[0]["net"] == D("66.06")
assert expected([product], offline=True)[0]["net"] == D("-4.00")
assert expected([{"base": "100", "tax": "0", "ship": "0"}])[0]["net"] == D("92.40")
assert redemption("50", "150", "138.65", "138.65", "150") == D("46.22")
assert expiry("92.40") == {"hotel": D("64.68"), "ryse": D("27.72")}
```

## 9. Checking queries for 337

Column names come from the API documentation, except `created_at`, which is in the person's own query. **Unconfirmed:** none of these has been run, so if a column is refused, check its name first. Replace the values in `< >`.

**Payout rows for one item**

```sql
SELECT order_item_id, orders_id, transaction_type, item_type,
       item_base_price, item_service_charge, item_service_charge_tax, item_tax, item_incl_tax,
       shipment_base, shipment_tax, shipment_incl_tax, item_gross, order_gross,
       received_by_ryse, gateway_fee, prorated_item_gateway_fee, prorated_shipment_gateway_fee,
       ryse_fee, property_payout, treasury_amount, created_at
FROM orderitempayouts
WHERE organisation_id = <ORG_ID> AND order_item_id = '<ITEM_ID>'
ORDER BY created_at DESC;
```

**Voucher ledger for one item**

```sql
SELECT voucher_id, orders_id, order_item_id, redeem_order_id, txn_type, outcome, payment_mode,
       base_value, redeemed_amount, expiry_amount, payout,
       current_balance, remaining_balance,
       treasury_opening_balance, treasury_credit, treasury_closing_balance, created_at
FROM voucherpayouts
WHERE organisation_id = <ORG_ID> AND order_item_id = '<ITEM_ID>'
ORDER BY created_at DESC;
```

For a voucher used to pay, search by the item on which the voucher was **bought**, not the new order's item. In earlier results the Redeemed row carried the purchase order's item ID.

**Duplicate payout rows**

```sql
SELECT order_item_id, transaction_type, COUNT(*) AS row_count
FROM orderitempayouts
WHERE organisation_id = <ORG_ID>
GROUP BY order_item_id, transaction_type
HAVING COUNT(*) > 1;
```

Custom refunds can rightly give one item several refund rows. A second row for the order itself is a fault.

### What to compare

| Check | Column | Must equal |
|---|---|---|
| Price | `item_base_price` | Price after promo + service charge. Not lowered by a voucher payment |
| Tax | `item_tax` | Tax on item base, including service charge |
| Money in | sum of `received_by_ryse` | Card money taken for the order |
| Gateway | sum of the gateway shares | The order's gateway fee, to the penny |
| Ryse fee | `ryse_fee` | 4% of the part not paid by voucher |
| Hotel | `property_payout` | Product: collected − gateway − Ryse fee. Voucher sale: 0 |
| Treasury | `treasury_amount`, and `treasury_closing_balance` on the Issued row | Voucher sale: collected − gateway − Ryse fee. Not empty for a complimentary voucher |
| Balance | `remaining_balance` | Balance after this event, not before it |
| Rows | row count | One order row per unit, one ledger row per event, no duplicates |

## 10. Known traps

| You see | Before you call it a fault |
|---|---|
| No rows | Has 10 seconds passed? Right `organisation_id`? Right `item_id`, as text? Is the order paid or approved? |
| Unexpected columns | Someone else changed query 337. Save and run again |
| Amounts slightly high | Staging's gateway rate is 1.9%, not 3.5% |
| Gateway fee too small on a delivery order | An earlier check found that the screen shows only the item's share (2.18), while the payout deducts the full share (2.40). Look at both prorated gateway columns |
| Delivery charged several times | Staging charges it on every item line (Q6) |
| Voucher refused at checkout | Are the recipient email and the cart email the same? |
| 401 | The token has expired. Ask for a new one |
| Not covered by a rule | Check Q1 to Q11 in the rules document. Report it as open, not as a fault |

## 11. How to report a result

One block per case. Leave out names, emails, voucher codes and tokens.

```text
Case:        TC-019
Order:       <increment_id>, item <item_id>, organisation <id>
Result:      Pass / Fail / Blocked / Open rule (Q number)
Field:       orderitempayouts.received_by_ryse
Expected:    80.00  (card money, rule in section 8)
Actual:      60.00
Difference:  -20.00
Evidence:    query 337 result at <time>; Magento values used
Cause:       Confirmed, with the line of query 175 / Suspected / Not known
Suggested change: shown separately, for the person to make
```

Separate what you saw, what the rule says and what you suspect. Call a cause confirmed only when you can point to the part of query 175, or to the mapped value, that produces the wrong number.

## 12. Still missing

| Needed | Why |
|---|---|
| The SQL of query 175 | To confirm the causes in section 7 |
| One Magento order response for a promo order and one for a voucher order | To see what `discount_amount`, `base_discount_amount` and `paid_by_voucher` hold |
| URL and payload of `get-payment-new`, and the calls to create a cart and order | To place orders by API |
| A sample response from `fetch_orders`, F and H | To know which field fills `pk`, `item_store_id` and the rest |
| How SQL in 337 refers to values in `data` | To use changing values without saving the query each time |
| Answers to Q1 to Q4 and Q10 | They change the expected amounts |
