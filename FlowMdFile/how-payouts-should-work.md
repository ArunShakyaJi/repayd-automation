# How Ryse payouts should work

Built from the four files shared on 26 December 2026 and the Ryse Settlement Report. Full source text: [payout-source-files.md](payout-source-files.md). Test cases: [payout-test-cases.md](payout-test-cases.md).

**Which rule applies when sources disagree:** the newest dated one. The 23 December review by TechLeads corrects two rules in the 18 and 25 November documents:

1. There is **no Ryse fee on the part of an order paid by voucher**.
2. The **Ryse fee is returned on refunds**.

This document describes how payouts should work, not what staging does today. Differences are in [section 11](#11-where-staging-differs-today). Points marked **(open)** are not settled by any source and are listed in [section 12](#12-decisions-still-needed).

All amounts use a 10% tax-exclusive store, £10 delivery taxed at 10%, and the documented gateway fee, unless stated.

## 1. In short

- **Product paid by card:** the hotel gets the money collected, less the gateway fee and the 4% Ryse fee.
- **Voucher paid by card:** the hotel gets nothing at sale. The money, less both fees, waits in treasury.
- **Voucher redeemed:** treasury is released to the hotel in proportion to the amount used.
- **Voucher expired:** what is left in treasury is split 70% hotel, 30% Ryse.
- **Paid offline:** the hotel already has the cash, so it owes Ryse the 4% fee.
- **Complimentary voucher:** no fee, no treasury, no payout.
- **Refund:** the hotel bears the refund and the gateway fee, and Ryse returns its fee.
- **Each payout period:** Ryse's outstanding amounts are settled first, then the hotel is paid.

## 2. Rates

| Setting | Value | Charged on |
|---|---|---|
| Gateway fee | 3.5% + £0.10 per payment **(open: staging charges 1.9% + £0.10)** | Card money received, including tax and delivery. Never refunded; the hotel bears it |
| Ryse fee | 4% | Item Base Price, only for the part not paid by voucher |
| Expiry split | 70% hotel, 30% Ryse | Treasury left when the voucher expires |
| Tax | Set per store, inclusive or exclusive | Item price plus service charge. Delivery follows the same setting |
| Service charge | Store-wide % or fixed amount, per unit | Price before discount. Default: off for products, on for service vouchers, off for monetary vouchers |

**Rounding:** to 2 decimals, half up, at each step. When a split leaves a penny over, one row must carry it so the rows add up to the order. The test workbook uses the last row **(open)**.

## 3. How to calculate an order

Do this once per order, with one row per unit.

1. **Service charge** = service charge % × price before discount
2. **Item Base Price** = price after discount + service charge
3. **Tax on item** = tax rate × Item Base Price. In a tax-inclusive store: tax = price − price ÷ (1 + rate)
4. **Item Gross** = Item Base Price + tax + delivery + tax on delivery
5. **Order Gross** = all Item Gross added up
6. **Card money** = Order Gross − voucher amount − offline amount
7. **Collected by Ryse** (row) = card money × Item Gross ÷ Order Gross
8. **Gateway fee** (order) = 3.5% × card money + £0.10, or £0 if there is no card money
9. **Gateway share** (row) = gateway fee × row collected ÷ card money
10. **Ryse fee** (row) = 4% × Item Base Price × (Order Gross − voucher amount) ÷ Order Gross
11. **Product:** hotel payout = collected − gateway share − Ryse fee
12. **Voucher:** treasury = collected − gateway share − Ryse fee, and hotel payout = £0

**Step 10 is my reading (open).** The review says there is no Ryse fee on the voucher part, but not how to divide it when the order also has tax or delivery. I used the same proportion the documents use for card money. It reproduces the review's figures for TC-054 (fee 2.80, treasury 65.77), but that order has no tax or delivery, so it does not prove the method.

### Worked examples

| Order paid by card | Item Base | Item Gross | Collected | Gateway | Ryse fee | Hotel payout |
|---|---|---|---|---|---|---|
| Product £100, delivery | £100.00 | £121.00 | £121.00 | £4.34 | £4.00 | £112.66 |
| Product £100, 10% service charge, delivery | £110.00 | £132.00 | £132.00 | £4.72 | £4.40 | £122.88 |
| Two products £100 + £50, pickup: row 1 | £100.00 | £110.00 | £110.00 | £3.92 | £4.00 | £102.08 |
| Two products £100 + £50, pickup: row 2 | £50.00 | £55.00 | £55.00 | £1.96 | £2.00 | £51.04 |

| Voucher paid by card | Collected | Gateway | Ryse fee | Treasury | Face value | Hotel payout |
|---|---|---|---|---|---|---|
| Monetary £150 | £150.00 | £5.35 | £6.00 | £138.65 | £150.00 | £0.00 |
| Monetary £100 with 20% promo | £80.00 | £2.90 | £3.20 | £73.90 | £100.00 | £0.00 |
| Service £100, 10% service charge, 10% tax | £121.00 | £4.34 | £4.40 | £112.26 | £100.00 | £0.00 |

**Face value** is the price before tax, service charge and discount. It is what the customer can spend. Quantity 3 means three vouchers, each with its own ledger and treasury.

## 4. What changes with the way an order is paid

| Paid by | Collected by Ryse | Gateway fee | Ryse fee | Hotel payout on the order row |
|---|---|---|---|---|
| Card (storefront or payment link) | Full amount | On the full amount | 4%, taken at capture | Product: the calculation above. Voucher: £0 |
| Offline | £0 | £0 | 4%, not taken at capture; goes to Ryse Payout | −Ryse fee |
| Voucher + card | Card part only | On the card part | 4% on the part not paid by voucher | Collected − gateway − Ryse fee |
| Voucher + offline | £0 | £0 | 4% on the part not paid by voucher; goes to Ryse Payout | −Ryse fee |
| Voucher only | £0 | £0 | £0 | £0 |
| Complimentary (vouchers only) | £0 | £0 | £0 | £0 |
| Failed, cancelled before payment, or rejected | No payout rows | – | – | – |

**When a voucher is used to pay**, it always gets its own Redeemed row, whether the rest is paid by card, offline or not at all. That row is how the hotel receives the voucher's treasury.

**Example: £121 product order, £50 paid by a £50 voucher (treasury £46.15)**

|  | Rest (£71) by card | Rest (£71) offline |
|---|---|---|
| Collected | £71.00 | £0.00 |
| Gateway fee | £2.59 | £0.00 |
| Ryse fee (4% × 100 × 71 ÷ 121) | £2.35 | £2.35 |
| Hotel payout, order row | £66.06 | -£2.35 |
| Redeemed row, paid to the hotel | £46.15 | £46.15 |
| Goes to Ryse Payout | £0.00 | £2.35 |

## 5. Vouchers after the sale

### Redemption

- **Payout** = amount redeemed ÷ face value × **original** treasury
- Treasury and balance both go down after each redemption, and both must be stored rounded to 2 decimals.
- The redemption that empties the balance pays out all the treasury left, so nothing is stranded.
- More than the balance is refused.
- A single-use voucher must be redeemed in full.
- Offline and complimentary vouchers get a Redeemed row for the balance, with payout £0.

### Expiry

- The voucher can be used through its last valid day. The daily job expires it after that.
- **Ryse share** = 30% × treasury left. **Hotel share** = treasury left − Ryse share.
- The split is on treasury, not on face value.
- No money moves in Repayd at expiry. Ryse's share waits for the next payout cycle.
- Running the job twice must not add rows.
- **Offline voucher:** Ryse share = 30% × the unused part of the Item Base Price, recovered from a later hotel payout. Whether a 70% hotel row is also written is **open**.
- **Complimentary voucher:** one Expired row, with no split.
- An expired voucher cannot be redeemed or refunded.

### Reinstatement

- Two negative rows reverse the split, dated on the day of reinstatement. The earlier period is not changed.
- Ryse's share is transferred back from the Ryse payout channel to the hotel's pay-in.
- Treasury and balance are restored, and later redemptions pay as normal.

### Example: £150 monetary voucher paid by card

| Event | Hotel | Ryse | Treasury left | Balance left |
|---|---|---|---|---|
| Sold | £0.00 | £6.00 fee | £138.65 | £150.00 |
| £50 redeemed | £46.22 | – | £92.43 | £100.00 |
| Expires | £64.70 | £27.73 | £0.00 | £0.00 |
| Reinstated | -£64.70 | -£27.73 | £92.43 | £100.00 |
| £100 redeemed | £92.43 | – | £0.00 | £0.00 |

## 6. Refunds and cancellations

**Rules**

- The property's operations person chooses Full Amount, Exclude Shipment or Custom Amount.
- The maximum is what the customer paid by card for that item. It covers all refunds on the item together. Anything above is refused.
- Every refund writes a refund row, dated on the refund day. The original row is not changed.
- The gateway fee is not returned, so the hotel bears it.
- The Ryse fee is returned **(changed 23 December)**.
- If the order was partly paid by voucher, only the card part is refunded. The voucher used is not reinstated.
- In a multi-item order, only the refunded item is affected.

**Formulas for a full refund**

- **Product:** refund row = −(amount refunded) + Ryse fee returned
- **Unused voucher:** refund row = −(amount refunded − treasury reversed) + Ryse fee returned. The voucher becomes Cancelled.
- **Offline order:** the hotel refunds the customer itself. Refund row = +Ryse fee returned

| Full refund of | Original row | Refund row | Hotel is left with | Which is |
|---|---|---|---|---|
| Product, £121 by card | £112.66 | -£117.00 | -£4.34 | The gateway fee |
| Unused £150 voucher, by card | £0.00 | -£5.35 | -£5.35 | The gateway fee |
| £121 order, £50 by voucher and £71 by card | £66.06 | -£68.65 | -£2.59 | The gateway fee on the card part |
| Offline product, £100 base | -£4.00 | £4.00 | £0.00 | Nothing owed |

**Open:** how much of the Ryse fee is returned on a partial refund, and how the returned money moves in Repayd.

**Not refundable:** a voucher that has been partly redeemed, or one that has expired.

**Unpaid order cancelled:** status Cancelled, no payout rows, and the payment link stops working.

**Chargebacks and disputes:** nothing happens on the Ryse side.

## 7. What each record must show

**Order item payout row**, one per unit: Item Base Price, tax on item, delivery, tax on delivery, Item Total for this item only, collected by Ryse, gateway fee share, Ryse fee, hotel payout, payment mode. The gateway fee shown must be the same figure that is deducted.

**Voucher ledger**, one row per event: Issued, Comp Voucher Issued, Redeemed, Expired, Reinstated, Cancelled. Each row shows treasury movement, balance left, payout and outcome. The Issued row always has payout £0, including for offline vouchers, because the fee is already on the order row.

## 8. Payout summary for each period

One summary per hotel per period (weekly, biweekly or monthly), built once when the period closes.

| Field | What it adds up |
|---|---|
| Order Payout | Hotel payout of all order and refund rows, plus any Ryse fee not taken at capture (added back so the hotel is not charged twice) |
| Voucher Payout | Redemption payouts + 70% expiry shares − reversals |
| Ryse Payout | Ryse fees not taken at capture + 30% expiry shares − reversals |
| Hotel payout (net) | Order Payout + Voucher Payout. It can be negative and is stored as it is |

**Ryse fee not taken at capture** = Ryse fee − the smaller of (Ryse fee) and (collected − gateway share), never below £0. In practice this now means offline orders. Because there is no fee on the voucher part, the card part almost always covers its own fee.

**Dates:** orders count on their payment date; refunds, redemptions, expiries and reinstatements on the day they happen. Closed periods never change.

### Payout cycle

1. **Money available** = this period's hotel payout + Ryse's share of online vouchers that expired in the period, if the total is above £0.
2. **Ryse first.** Settle pending Ryse payouts, oldest first, each in full. Stop at the first one that cannot be covered.
3. **Transfer, then mark.** Set Settled only after the Repayd transfer is done.
4. **Then the hotel.** Add what is left to earlier hotel payouts still pending.
5. **Minimum payout.** If the total meets the hotel's minimum, pay it and mark those periods Settled. Otherwise they stay Pending.

- Nothing is settled in part, and no settlement may take pay-in below £0. Only a refund can.
- Hotel and Ryse statuses are independent of each other.
- A Ryse payout that is never covered is invoiced to the hotel.
- A negative Ryse payout is Settled only when the money is moved back to pay-in. It is not netted against the next hotel payout.

### Example: one week with every kind of row

| Event | Order Payout | Voucher Payout | Ryse Payout |
|---|---|---|---|
| Product, £121 by card | £112.66 |  |  |
| Offline product, £100 base | £0.00 (−4.00 + 4.00) |  | £4.00 |
| £150 voucher sold by card | £0.00 |  |  |
| Full refund of an earlier £121 card order | -£117.00 |  |  |
| £100 card voucher (treasury £92.40) expires unused |  | £64.68 | £27.72 |
| **Total** | -£4.34 | £64.68 | £31.72 |

- **Hotel payout** = -£4.34 + £64.68 = **£60.34**
- **Money available** = £60.34 + £27.72 = £88.06
- **Ryse is settled** £31.72, in full
- **The hotel is paid** £88.06 − £31.72 = **£56.34**, if that meets its minimum

This assumes the £4.00 fee returned on the refund is back in pay-in before the cycle runs **(open)**.

## 9. How the money moves in Repayd

| From | To | What | When |
|---|---|---|---|
| Customer | Hotel pay-in | All card money | At payment |
| Hotel pay-in | Repayd | Gateway fee | At payment |
| Hotel pay-in | Ryse payout channel | 4% Ryse fee, for products and vouchers | At once |
| Hotel pay-in | Stays, held as treasury | Voucher money | Until redeemed or expired |
| Hotel pay-in | Hotel payout channel, then hotel bank | Product money, redemptions, 70% expiry shares | Each payout cycle |
| Hotel pay-in | Ryse payout channel | 30% expiry shares and fees not taken at capture | Each payout cycle, before the hotel |
| Hotel pay-in | Customer | Refunds | At once; can take pay-in below £0 |
| Ryse payout channel | Hotel pay-in | 30% share of a reinstated voucher | On reinstatement |
| Ryse payout channel | Hotel pay-in | Ryse fee returned on a refund | **(open)** |

Offline orders skip this flow.

## 10. Statuses, jobs and access

- **Order:** Pending Payment → Confirmed, or Failed. Complimentary: Pending Approval → Approved → Confirmed, or Rejected.
- **Voucher item:** Pending Issuance → Voucher Issued. **Product item:** To Be Shipped → Shipped.
- **Expiry job:** daily, and safe to run again.
- **Summary job:** at the end of each hotel's period. The tiles must equal the sum of the rows.
- **Payout cycle:** at each hotel's payout frequency.
- **Hotel users** see their own rows and summary, without the Ryse Payout column. **Ryse finance** sees everything.
- **CSV export** must match the screen.

## 11. Where staging differs today

From the test workbook (16 to 22 December) and the 23 December review. I have not checked staging myself.

| Area | What staging does | What it should do | Evidence |
|---|---|---|---|
| Gateway rate | Charges 1.9% + £0.10 | 3.5% + £0.10, unless the rate is confirmed as 1.9% | Observation 1 |
| Gateway penny | Three shares of 0.98 against a 2.95 fee | Shares add up to the fee | TC-020 |
| Gateway fee column | Shows 2.18 but deducts 2.40 | Show the amount deducted | Observation 14 |
| Service charge tax | Missing on product rows (10.00, not 10.50). Fixed for vouchers | Tax on price + service charge | TC-005, 007; review of TC-018 |
| Promo on a voucher | Discount taken twice: collected 60, not 80. The later status columns disagree on whether it is fixed | Collected = card money | TC-019, 038 |
| Offline voucher | −4.00 on both the order row and the Issued row | Only on the order row | TC-021 |
| Rejected complimentary order | Creates a payout row; status is Cancelled | No row; status Rejected | TC-023 |
| Complimentary voucher | Treasury stored as empty; order header shows a Ryse fee | Treasury 0, fee 0 | TC-022, 026 |
| Voucher used to pay | No Redeemed row when the rest is card or offline | A Redeemed row every time | TC-049, 050, 052, 053, 054 |
| Voucher + card | Voucher amount deducted twice from collected | Collected = card part | TC-049, 052, 054 |
| Balance after redemption | Wrong balance on the Redeemed row; treasury not rounded | Balance after this redemption | TC-029, 032, 037 |
| Single-use voucher | Can be used in parts; no such setting exists | Refuse a partial redemption | TC-033 |
| Expiry amount | Split on face value: 30 / 70, not 28.22 / 65.85. A later developer note says this is fixed | Split on treasury left | TC-040 |
| Expiry timing | Rows written on the last valid day, and the voucher stayed usable. Later notes say vouchers are not expiring at all | Expire after the last valid day, then block use | TC-040, 044, 045 |
| Product refunds | No refund row, no maximum check, delivery left out of Full Amount | As in section 6 | TC-067 to 075 |
| Ryse fee on refunds | Never returned | Returned | Review of TC-073 |
| Ryse fee transfer | Moved for all 38 voucher card orders, none of 13 product card orders | Moved for both | Review of TC-085 |
| Summary and payout cycle | Not running; all tiles show 0 | Run at each period end | TC-059 to 066 notes, TC-097 |

## 12. Decisions still needed

| # | Question | Why it matters |
|---|---|---|
| Q1 | Is the gateway fee 3.5% + £0.10, or the 1.9% + £0.10 staging charges? | Changes every card payout |
| Q2 | On an order part-paid by voucher, is the Ryse fee reduced in proportion to the whole order (used here), or by taking the voucher amount off the item price? | On the £121 order with a £50 voucher: £2.35 or £2.00 |
| Q3 | On a partial refund, how much of the Ryse fee is returned? | Not stated; needed for Custom Amount refunds |
| Q4 | How does a returned Ryse fee move? From the Ryse channel back to pay-in, and in which summary field for offline orders? | Without it, pay-in is short by the fee |
| Q5 | Which row carries the leftover penny? | The last row is assumed |
| Q6 | Is delivery charged once per order or once per item line? If once, which item carries it? | Test data says once; staging charges every line |
| Q7 | When an offline voucher expires, is a 70% hotel row written? | Staging writes one with payout 0 |
| Q8 | In a tax-inclusive store, is service charge inside the listed price or added on top? | Changes Item Base Price |
| Q9 | If an unused voucher is partly refunded, how much treasury is reversed, and does it stay active? | Not stated |
| Q10 | If someone redeems part of a single-use voucher, is it refused, or is the rest forfeited? | The rule says refused; the Expected Payout sheet says "GBP 40 forfeited" |
| Q11 | Can hotel users see Ryse's expiry rows and the Ryse payout status? | Needed for the access test |

## 13. Settlement Report questions these files answer

Questions C1 to C14 are in section 8 of [ryse-settlement-calculations.md](ryse-settlement-calculations.md).

| Question | Answer | Source |
|---|---|---|
| C1: fee on complimentary vouchers | £0 | Both November documents |
| C2: product refunds | The hotel bears the gateway fee; the Ryse fee is returned. Partial refunds are open (Q3) | 18 Nov document, 23 Dec review |
| C3: voucher refunds | −(refund − treasury reversed), plus the Ryse fee returned. The hotel is left paying the gateway fee | 25 Nov RF4, 23 Dec review |
| C4: tax-inclusive prices | Divide by (1 + rate): £99 is £90 + £9 | 18 Nov document |
| C5: Ryse fee on vouchers | From treasury when paid by card; from the hotel payout when offline | 18 Nov document |
| C6: voucher balance | Payout uses the original treasury; the running balance goes down each time | 25 Nov Redemption section |
| C7: gateway fee on voucher delivery | Does not arise today: vouchers have no delivery | 18 Nov document |
| Rounding | 2 decimals, half up, at each step. The penny row is open (Q5) | 25 Nov document |
| Fees | Ryse fee 4%. The gateway fee is documented as 3.5% + £0.10, not the report's 3%, and the rate is open (Q1) | All files |

The 25 November document asks why the Settlement Report shows a £20.46 gateway fee. That report uses 3% as an example rate, and 3% × £682 = £20.46.
