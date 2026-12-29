# Ryse payout source files, converted

The four files shared on 26 December 2026, converted to Markdown. The wording is the source's own, including its errors. Repeated page headers and page numbers are left out.

| Part | Source file | Contents |
|---|---|---|
| 1 | payout revised docs heena.pdf | "Ryse payouts – how it should work", 18 Nov 2026, 15 pages |
| 2 | repayd test cases and formulas.pdf | "Ryse Payouts – Formula & Test Reference", 25 Nov 2026, 22 pages |
| 3 | failed cases of repayd.pdf | "Payout Flow – pass cases not correct", 23 Dec 2026, 4 pages |
| 4 | Payout Flow Another markdown.xlsx | 95 test cases (41 Pass, 30 Fail, 24 Pending), expected payouts and actual payouts |

**Part 3 is newer than Parts 1 and 2 and changes two of their rules:** no Ryse fee on the part paid by voucher, and the Ryse fee is returned on refunds.

## Part 1: Ryse payouts – how it should work

Nov 18, 2026 ·  @TechLeads

Every order item gets one payout row, and every voucher gets a ledger. The hotel is paid what Ryse collected for that item, less the gateway fee and the 4% Ryse fee. Voucher money waits in treasury until it is redeemed or expires.

**Built from:** the Key Notes PDF (Settlement & Taxes & Misc), the Ryse Settlement Report workbook (Pro-rated Item Split, Voucher Ledger, Order-Item reports, Sale & Tax), product-owner decisions of 4, 10, 11, 20 and 23 Nov 2026, the voucher-expiry payout LLD (19 Nov 2026), and staging test runs in orgs Payouttestno4 and Payouttestno11. Where staging behaves differently today, the bug is noted in the same section.

### Rates and money terms

| Setting | Value | Rule |
|---|---|---|
| Gateway fee | 3.5% + £0.10 per payment | Charged on what the gateway received; always borne by the hotel, never refunded |
| Ryse fee | 4% of Item Base Price | Taken when the order is placed; never given back on a refund |
| Expiry split | 70% hotel / 30% Ryse | Applies to the unused part of an expired voucher |
| Tax setting | One per store: inclusive or exclusive | Product Settings switch; shipping is taxed and follows the same switch (there is no separate shipping switch) |

**Terms used below:**

- **Item Base Price:** item price excluding tax, after discount, plus any service charge (worked out on the price before the discount).
- **Item Gross:** item incl. tax + shipment incl. tax. All items' Item Gross add up to the Order Gross (what the customer owes).
- **Collected by Ryse:** the share of the money that reached the Ryse gateway, split across items by Item Gross ÷ Order Gross.
- **Treasury:** voucher money Ryse holds for the hotel until the voucher is used or expires.
- **Hotel payout:** what the hotel gets for that row. It can be negative (a refund, or a Ryse fee the hotel bears); see Ryse payout settlement for which fees go to Ryse Payout.

### Product orders

A product's payout is final at order time: the hotel gets its share of what was collected, less its share of the gateway fee and the 4% Ryse fee.

1. Create one payout row per order item (one per unit when quantity is more than 1).
2. Store on each row: Item Base Price, tax on item, shipment, tax on shipment, and Item Total = the sum of those four for **this item** (not the whole order).
3. Split the money received by the gateway across items: Collected = received × Item Gross ÷ Order Gross.
4. Split the gateway fee the same way: fee share = gateway fee × item collected ÷ total received. A bigger item carries more of the fee, never an even split. When a split leaves a penny over, the hotel payout takes it.
5. Ryse fee = 4% × Item Base Price.
6. Hotel payout = item collected + shipment collected − their gateway fee shares − Ryse fee.

**Example** (tax exclusive, 10% tax, shipping not taxed): a £100 item + £10 tax + £10 shipping = £120 paid by card.

| Line | Amount |
|---|---|
| Collected | £120.00 |
| Gateway fee (3.5% × 120 + 0.10) | −£4.30 |
| Ryse fee (4% × 100) | −£4.00 |
| Hotel payout | £111.70 |

- **Tax inclusive store:** the listed price already holds the tax; tax = price − price ÷ (1 + rate), and Item Base Price is the price without it.
- **Pickup:** shipment and its tax are 0; nothing else changes.
- **Special price or promo code:** Item Base Price is the price after the discount; the Ryse fee follows it.
- **Staging today:** the gateway fee is split evenly per row, not by value (bug 8), and Item Total shows the whole order's total. Store 1036 does not tax shipping, but shipping should be taxed.

### Service charge

Service charge is part of the item's price: it is taxed, it sits inside Item Base Price, and it follows the item through payout, Ryse fee, treasury and refunds.

- **Where it applies by default:** products off, service vouchers (spa, set lunch) on, monetary vouchers off. The admin can switch it per item. It is a store-wide default: a % or a fixed amount.
- **Amount:** worked out per unit (quantity 2 = twice the charge, not more), on the price before any discount or promo code. Payout rows have no separate service-charge field; it sits inside Item Base Price.
- **Tax:** charged on price + service charge.
- **Item Base Price** = price + service charge, so the Ryse fee (4%) and the proration include it.
- **Products:** the hotel gets the service charge at order time, inside its payout.
- **Vouchers:** the face value stays the price before service charge. The service charge goes into treasury with the rest and reaches the hotel on redemption.
- **Refunds:** returned with the item; Ryse keeps its 4%.

**Example** (tax exclusive, 10% tax, 10% service charge): a £100 item + £10 service charge + £11 tax + £10 shipping = £131 paid.

| Field | Should be | Staging today |
|---|---|---|
| Item Base Price | £110 | £100 |
| Tax on item | £11 | £10 |
| Gateway fee | £4.69 | £4.69 |
| Ryse fee | £4.40 | £4.00 |
| Hotel payout | £121.91 | £111.70 |

Staging leaves the service charge and its tax out of the payout row, so £11 of every such order goes to nobody (order P-2DQU-470689). Also seen: service charge doubled at quantity 2 (N2), and admin orders adding it to items that have it switched off (N6).

### Voucher sales

Selling a voucher pays the hotel nothing yet: the gateway fee and the 4% Ryse fee come out of the money received, and the rest goes into treasury.

- **Treasury** = voucher's collected amount − its gateway fee share − its Ryse fee (when paid by card). Tax on a voucher stays in treasury and is paid out on redemption.
- **Ryse fee** = 4% of the voucher's base price. Paid by card: the fee is deducted from the money before treasury is set, so the order row's hotel payout is not negative (Settlement Report, Order-Item report ORD-340: treasury £465, hotel payout £0 on the voucher). Paid offline: nothing can be deducted, so the hotel payout is −fee and the fee goes to that period's Ryse Payout (agreed 23 Nov, replacing the 10 Nov reading).
- **Face value** = the voucher's price before tax and service charge (agreed 11 Nov). This is what the customer can spend.
- **Discount or special price:** face value stays the full price; treasury is built from what was actually paid.
- **Quantity more than 1:** one voucher and one ledger "Issued" row per unit, each with its own treasury.
- **Monetary (cash) vouchers:** no tax and no service charge by default; the store may switch tax on as an exception.
- **Shipment on vouchers:** none today (future option).

**Example:** a £150 monetary voucher paid by card. The order row's hotel payout is £0.

| Line | Amount |
|---|---|
| Collected | £150.00 |
| Gateway fee (3.5% × 150 + 0.10) | −£5.35 |
| Treasury | £138.65 |
| Ryse fee (4% × 150), taken before treasury | −£6.00 |

**Staging today:** with quantity 3 each voucher's treasury is £49.41 instead of £46.22, because the gateway fee is not split per voucher (N5).

### Redemption, expiry and reinstatement

Each redemption releases treasury to the hotel in proportion to the face value used; at expiry the rest of the treasury is split 70% hotel / 30% Ryse.

- **Ledger:** every event is a row on the voucher: Issued, Redeemed, Expired, Reinstated, Cancelled. Each row shows treasury movement, balance left and payout.
- **Redemption payout** = amount redeemed ÷ face value × original treasury. Treasury goes down by the same amount.
- **Over-redemption:** more than the balance is refused; a single-use voucher must be redeemed in full.
- **Expiry:** a scheduled job runs once a voucher passes its end date. Unused treasury → 70% hotel, 30% Ryse, written as VoucherPayouts rows only. No money moves in Repayd at expiry; Ryse's share is settled later in the payout cycle (see Ryse payout settlement). Running the job again must not add more rows.
- **Reinstatement** (after full or partial expiry): reversal rows undo the split, the balance comes back, and later redemptions pay out as normal. The reversal rows are negative VoucherPayouts ledger rows in the period of the reinstatement: the hotel share counts in that period's Voucher Payout, the Ryse share in its Ryse Payout (agreed 20 Nov).
- **Complimentary vouchers:** treasury 0. Redemption and expiry rows are kept for balance tracking, with no payout and no split.
- **Offline-paid vouchers:** the hotel already holds the money, so treasury is 0 and redemption pays 0. At expiry Ryse's 30% share, worked out on the unused part of the Item Base Price, is written as a VoucherPayouts row (payment_mode Offline) and settled from a later hotel payout, the same way as an online voucher.
- **Cancelling an unused voucher:** the customer is refunded from treasury; the hotel bears the gateway fee; Ryse keeps its fee.

**Example** (Settlement Report VCH-1223 / VCH-9999, with the Ryse fee taken out of treasury): face £150, treasury £113.27 (the sheet's £119.27 less the £6 fee).

| Event | Payout to hotel | Treasury left |
|---|---|---|
| Redeem £25 | £18.88 | £94.39 |
| Voucher expires (£125 unused) | £66.07 hotel + £28.32 Ryse | £0 |

**Staging today:** no voucher has expired since 11 Nov: 1-day vouchers are still Active and redeemable 5 days later, and the summary tiles stay at £0. The expiry and summary jobs are not running (N9).

### Order types and payment modes

How an order was paid only changes what Ryse collected; the 4% Ryse fee is charged on every paid order type.

| Order type | How it is paid | Payout effect | Staging today |
|---|---|---|---|
| Storefront | Card via Repayd | As in Product orders and Voucher sales | Checkout sometimes stalls with no message (N8); customer sign-in fails silently but should work |
| Admin standard | Payment link emailed to the customer, card | Same as storefront | Adds service charge to items without it (N6) |
| Admin offline | Hotel takes the money; finance enters bank reference and approves | Collected by Ryse 0, gateway fee 0, hotel payout = −Ryse fee (counts as Ryse payout) | Works |
| Complimentary | Nothing paid; vouchers only; needs staff approval with a reviewer note | No Ryse fee, no payout, treasury 0; ledger row "Comp Voucher Issued" | Works; Approved before Confirmed is expected |
| Bulk | Cart built from a CSV, then card, link or offline | Same as a multi-item order; a bad SKU or quantity rejects the whole upload | Works |
| Paid with a voucher | Voucher code at storefront checkout or on the admin payment panel | See below | Storefront: 401 on confirm (bug 3). Admin: 400 on payment (N1) |

**Paying with a voucher:**

- The voucher used gets a Redeemed row; its treasury pays the hotel as in Redemption. Buying a voucher with another voucher works the same way as any order: the voucher used is redeemed, and the new one is issued with its treasury built by the usual rule.
- The new order's Collected by Ryse is only the card part; that amount and its gateway fee are split across items by Item Gross.
- Ryse fee is still 4% of each item's base price, so a fully voucher-paid item shows a negative hotel payout.
- **Settlement Report example:** £832 basket, £150 paid by voucher, £682 by card, gateway fee £20.46 split across 3 items.

**Complimentary rules:** a product cannot be added; rejection ends the order as Rejected with no payout rows (staging leaves it Pending with a row: N4).

### Refunds and cancellations

A refund adds a negative row for the hotel; the hotel bears the gateway fee and Ryse never gives back its 4%.

- **Who decides:** the property's operations person picks the amount, up to the maximum (what the customer paid). The maximum applies to all refunds on the item together, not to each one. Anything above it is refused.
- **Options on screen:** Full Amount, Exclude Shipment, Custom Amount.
- **Product refund:** a refund row on that item: hotel payout = − amount refunded to the customer.
- **Voucher refund (unused):** treasury for that voucher is reversed; hotel row = − (amount refunded − treasury reversed). The voucher is cancelled.
- **Partly redeemed voucher:** cannot be refunded. Once any part of a voucher is redeemed, it is not refunded. An expired voucher cannot be refunded either.
- **Order partly paid with a voucher:** only the card part is refunded; the voucher used is not reinstated (customer service may issue a new one).
- **Offline order:** the hotel refunds the customer itself; the payout row keeps −Ryse fee.
- **One item of a multi-item order:** only that item's row changes.
- **Unpaid order cancelled:** status Cancelled, no payout rows, and its payment link stops working. Chargebacks and disputes: nothing is needed on the Ryse side.

**Staging today:** product refunds create no refund row (N3); a cancelled unpaid order stays "Pending Payment" and its payment link still takes £120 (N7); the over-maximum check was missing in the earlier run (bug 11).

### Statuses, jobs and settlement

Card money lands in the hotel's pay-in account; the Ryse fee moves out at once, treasury stays until redemption or expiry, and the rest is swept to the hotel on a schedule.

**Diagram: "Fees leave pay-in at once; voucher money waits in treasury"** (an image in the PDF, written out here)

- Customer pays by card (storefront or payment link) → Hotel pay-in (Repayd), where all card money lands: card payment
- Hotel pay-in → Repayd gateway fee (3.5% + £0.10 a payment): gateway fee
- Hotel pay-in → Treasury (voucher money held): voucher sales
- Hotel pay-in → Ryse payout channel (4% fee at order, 30% of expired treasury): Ryse fee 4%
- Hotel pay-in → Hotel payout channel (swept on the set frequency): product money, swept
- Treasury → Hotel payout channel: redeemed + 70% at expiry
- Hotel payout channel → Hotel bank

Caption: money flow · card payment to hotel bank

Refunds are taken from pay-in, and the hotel bears the gateway fee. Offline orders skip this flow. Ryse's share of an expired voucher does not move at expiry: it waits as a pending Ryse payout and is taken from a later hotel payout.

**Order statuses:** Pending Payment (online or offline, not paid yet) → Confirmed (paid), or Failed (payment failed: the order is not complete and no payout rows are created). Complimentary orders go Pending Approval → Approved → Confirmed. Cancelled and Rejected end an order.

**Order item statuses:** vouchers: Pending Issuance → Voucher Issued. Items: To Be Shipped → Shipped (pickup or delivery recorded).

**Scheduled jobs:**

- **Expiry job:** daily; expires vouchers past their end date and writes the 70/30 rows once.
- **Summary job:** runs on each hotel's payout frequency setting (weekly, biweekly or monthly); creates one PayoutSummary per hotel per payout period and fills the Payouts tiles. Tiles must equal the sum of the rows for the period.
- **Sweep:** pay-in → hotel payout channel → hotel bank at the configured frequency. Before the hotel is paid, pending Ryse payouts are settled from it in full, oldest first (see Ryse payout settlement). A negative or below-minimum hotel payout stays Pending and is covered first in the next cycle.

**Access:** hotel users see their own hotel's payout rows and summary, but not the Ryse Payout column. Ryse finance sees everything. Whether hotel users also see Ryse's own rows (the 30% expiry share rows and their reversals) is still open. This replaces the Key Notes line that the property has no access.

**Export:** the Payouts CSV must match the rows and totals on screen.

### Ryse payout settlement

Money owed to Ryse that Repayd did not take at capture is recorded per period and settled later from the hotel payout, in whole amounts, oldest first. This follows the voucher-expiry LLD (19 Nov) with the changes agreed on 20 Nov.

**Changes to the LLD agreed on 20 Nov:**

| LLD says | Agreed |
|---|---|
| ryse_payout holds the expiry Ryse share only | It also holds the Ryse fee on rows where the fee was not deducted at capture |
| No negative payout values are stored | Both can be negative in the summary: the hotel payout from refunds or reversals, the Ryse payout only from reinstatement reversals |
| Valid states: Hotel Settled with Ryse Pending or Settled | Hotel can also be Pending: a negative or below-minimum hotel payout waits for the next cycle |
| Available hotel payout is not defined | Ryse first, from this period's money in pay-in (hotel payout + online expiry Ryse shares); then what is left plus earlier Hotel-Pending periods, paid if it meets the hotel's minimum |
| Only Ryse status fields | No change needed: the existing status, settlement_date and settlement_reference columns already refer to the hotel settlement; the LLD adds only the ryse_ ones |

**At voucher expiry (as in the LLD):**

- Work out the hotel and Ryse shares, for online and offline vouchers.
- Write the VoucherPayouts rows only; each has payment_mode = Ryse (online) or Offline.
- No fund movement in Repayd. Ryse's share is settled in the payout cycle.

**How much of the Ryse fee was deducted at capture?** Per item row: deducted = the smaller of the Ryse fee and the item's card money after its gateway fee share (collected_by_ryse − gateway_fee). The rest of the fee goes to Ryse Payout. One rule covers every payment type, and never looks at whether the row is negative (refunds are negative too).

| How the order is paid | Card money for the item | Deducted at capture | To Ryse Payout |
|---|---|---|---|
| Card (products and vouchers) | Covers the fee | Full fee | £0 |
| Voucher + card for the rest | Usually covers the fee | Full fee | £0 |
| Voucher + a card part smaller than the fee | Less than the fee | What the card money covers | The rest |
| Offline, or voucher + offline | £0 | £0 | Full fee |
| Fully by voucher | £0 | £0 | Full fee |
| Refund row | Not a fee | – | – |

**Example:** item base £500 (Ryse fee £20), £490 paid by voucher, £10 by card. Gateway fee 3.5% × 10 + 0.10 = £0.45, so £9.55 of card money is left: £9.55 of the fee is deducted at capture and £10.45 goes to Ryse Payout.

**Payout summary: one row per hotel per payout period.** The payout job builds it when the period closes, on the hotel's weekly, biweekly or monthly setting. It is calculated once from the rows dated in that period and is never changed afterwards.

How to build it:

1. **Collect the period's rows.** Order-item payout rows: orders on their payment date, refunds on their refund date. Voucher ledger rows: redemptions, expiries and reinstatements on the day they happen.
2. **Work out each order row's fee not deducted at capture:** not deducted = Ryse fee − MIN(Ryse fee, collected_by_ryse − gateway_fee), never below 0. Card rows give £0. Offline and fully voucher-paid rows give the full fee. Refund rows give £0. This uses only the row's existing columns (collected_by_ryse is the amount actually received by Ryse); no new column is added to the order item payout table.
3. **Add up the four fields in the table below** and save them with status (the hotel settlement) = Pending and ryse_status = Pending. The payout cycle below then settles them.

| Field | What to add up | Can it be negative? |
|---|---|---|
| Order Payout | hotel_payout of every order and refund row, plus each row's not-deducted fee (added back because Ryse Payout charges it instead, so the hotel is not charged twice) | Yes, from refunds |
| Voucher Payout | payout of the hotel's voucher ledger rows: redemptions, expiry hotel shares (70%), and their reinstatement reversals (negative) | Yes, from reinstatements |
| Ryse Payout | each order row's not-deducted fee, plus expiry Ryse shares (30%, online and offline), plus their reinstatement reversals (negative) | Only from reinstatements |
| Hotel payout (net) | Order Payout + Voucher Payout | Yes: stored as it is, never set to £0 |

Rules:

- **This period only.** Amounts still pending from earlier periods are not added in. They stay on their own summaries and are found by status = Pending or ryse_status = Pending. There is no running balance.
- **Closed periods never reopen.** A refund of an earlier order, or a reinstatement of an earlier expiry, goes into the period in which it happens.
- Example 1 below shows the four fields for one period.

**Each payout cycle:**

1. **Ryse first.** Settle pending Ryse payouts oldest first, each in full only, from the money this period released in pay-in: the hotel payout plus the period's online expiry Ryse shares, whose money is already in pay-in (only if positive). Offline amounts are the only ones that really come off the hotel's side, because the hotel holds that cash. Stop at the first one that can't be covered; the rest stay Pending. A pending Ryse payout that is never covered is invoiced to the hotel (agreed 23 Nov).
2. **Move, then mark.** For each Ryse payout, make the Repayd transfer (pay-in → Ryse payout channel). Only when the transfer is done, set ryse_status = Settled, with its date and the transfer as ryse_settlement_reference.
3. **Then the hotel.** Add what is left to the hotel payouts of earlier Hotel-Pending periods, oldest first.
4. **Minimum payout.** If the total meets the hotel's minimum payout (set per hotel, by the hotel), pay it, and once the transfer is done mark every hotel period included Settled. Otherwise they all stay Pending.

Every transfer must be covered by money actually in pay-in, so a settlement never takes pay-in below zero: nothing is ever settled in part. A Ryse payout, or the hotel payout, is transferred only when pay-in holds its complete amount; if it doesn't (for example after a refund), that payout stays Pending in full and is tried again next cycle. Only a refund can take pay-in below zero, because it is debited straight away; later payments bring it back, as in Example 3. Each amount belongs to the period of its own date: orders on the payment date (when the order is confirmed); redemptions, expiries, refunds and reinstatements on the date they happen.

**Negative Ryse payout (reinstatement):** marked Settled only when the money is moved in Repayd from the Ryse payout channel back to the hotel pay-in channel. It is not netted into the next cycle's hotel payout (changed 23 Nov). nn

#### Example 1: one period with every kind of row

In one period the hotel has five events. Each becomes a row, and each row goes into one or two summary fields.

| Event | Row's hotel_payout | Goes into the summary as |
|---|---|---|
| Card product: £100 + £10 tax + £10 shipping = £120 | £111.70 (£120 − £4.30 gateway − £4 fee) | Order Payout +£111.70 |
| Offline order, £100 Item Base Price | −£4.00 (fee could not be deducted) | Order Payout £0 (fee added back); Ryse Payout +£4.00 |
| Card voucher sale, £150 | £0 (the £6 fee was taken before treasury) | Order Payout £0 |
| Refund of an earlier £120 card order | −£120.00 | Order Payout −£120.00 |
| Online voucher expires with £94.39 unused | 70% = £66.07 hotel, 30% = £28.32 Ryse | Voucher Payout +£66.07; Ryse Payout +£28.32 |

The summary for the period:

| Field | Calculation | Amount |
|---|---|---|
| Order Payout | 111.70 + 0 + 0 − 120.00 | −£8.30 |
| Voucher Payout | 66.07 | £66.07 |
| Hotel payout | −8.30 + 66.07 | £57.77 |
| Ryse Payout | 4.00 + 28.32 | £32.32 |

The payout cycle for the period:

| Step | Calculation | Result |
|---|---|---|
| 1. Money available in pay-in | hotel payout 57.77 + online expiry Ryse share 28.32 | £86.09 |
| 2. Settle Ryse | £32.32 fits in full; transfer pay-in → Ryse channel | ryse_status Settled |
| 3. Pay the hotel | 86.09 − 32.32 | £53.77 transferred; status Settled (if it meets the minimum) |

The hotel receives £4 less than its £57.77 hotel payout: that is the offline fee, whose cash the hotel already holds. The £28.32 expiry share was never part of the hotel's money.

#### Example 2: an order paid partly with a voucher

A £120 order (£100 Item Base Price, £10 tax, £10 shipping). The customer pays £50 with a voucher whose treasury is £46.15 (£50 − £1.85 gateway − £2 Ryse fee), and £70 another way.

|  | Rest (£70) paid by card | Rest (£70) paid offline |
|---|---|---|
| Order row hotel_payout | £70 − £2.55 gateway − £4 fee = £63.45 | −£4.00 (fee could not be deducted) |
| Counted in Order Payout | £63.45 | £0 (fee added back) |
| Voucher redemption, in Voucher Payout | £46.15 | £46.15 |
| Ryse Payout | £0 | £4.00 |

The gateway fee is charged only on the card part (3.5% × 70 + 0.10 = £2.55). The Ryse fee is always 4% of the full £100 Item Base Price.

#### Example 3: a negative period carried into the next

Period 2 has only a £70 refund and an offline order with a £4 fee. Period 3 has £200 of card sales.

|  | Period 2 | Period 3 |
|---|---|---|
| Hotel payout of the period | −£70 | £200 |
| Ryse Payout of the period | £4 | £0 |
| Pay-in before the cycle | −£70 (the refund is debited at once) | −£70 + £200 = £130 |
| Ryse settled | Nothing: pay-in can't cover £4, so it stays Pending | £4 for period 2, in full |
| Paid to the hotel | £0: period 2 stays Pending | £130 − £4 = £126, covering period 2 (−£70) and period 3 (£200) |
| Pay-in after the cycle | −£70 | £0 |
| Statuses after the cycle | P2: hotel Pending, Ryse Pending | P2 and P3: hotel Settled. P2: Ryse Settled |

#### Example 4: a reinstated voucher (negative Ryse payout)

The voucher from Example 1 expired in period 1: the hotel got £66.07 and Ryse got £28.32. In period 2 it is reinstated, so its £94.39 treasury must go back into pay-in.

| Step | What happens | Amount |
|---|---|---|
| 1. Reversal rows in period 2 | Hotel share reversed, in Voucher Payout | −£66.07 |
| 2. Reversal rows in period 2 | Ryse share reversed, in Ryse Payout | −£28.32 |
| 3. Ryse returns its share | Repayd transfer Ryse channel → hotel pay-in; then ryse_status Settled | £28.32 |
| 4. Hotel returns its share | Period 2's hotel payout is £66.07 lower, so that money stays in pay-in | £66.07 |

After step 4, pay-in again holds the full £94.39 treasury, and the voucher can be redeemed as normal. Period 1 is not changed.

**Statuses:** Hotel and Ryse are settled independently. Any pair is valid, e.g. Hotel Settled + Ryse Pending, or Hotel Pending + Ryse Settled (Ryse covered, but what is left is below the minimum).

**Payout Summary screen** Ryse admin: Order Payout, Voucher Payout, Ryse Payout, Net / Hotel Payout, Hotel Payout Status, Ryse Payout Status. Hotel admin: the same without Ryse Payout (whether Ryse Payout Status is hidden too is still open). Ryse Payout always shows the selected period's own amount.

**What this changes in testing:**

- VL-04 to VL-09: expiry adds VoucherPayouts rows with payment_mode, and no Repayd movement.
- RP-06 becomes: nothing moves at expiry; the share is settled in the payout cycle. RP-08 and RP-10 are replaced by the pending rules above.
- New cases: fee deducted or not by payment mode (card, offline, part voucher with card or offline, full voucher), checked from each row's existing collected_by_ryse (the amount actually received by Ryse) and gateway_fee, with no new column on the order item payout table; no double charge of a not-deducted fee; Ryse settlement oldest first, full only, stop rule; negative period stays Pending and is covered first next cycle; minimum payout; past periods unchanged; both status columns on the Ryse admin screen; the hotel screen without the Ryse Payout column.

## Part 2: Ryse Payouts – Formula & Test Reference

Nov 25, 2026 ·  @Quality Team

### Rates, rounding and core terms

Every payout in Ryse is built from three fixed rates and seven money terms; every formula later in this doc uses only these. Source: Ryse payouts – how it should work (Tech Leads, 18 Nov 2026) and the product-owner decisions it records.

**How to use this doc:** each section gives the rule, the formula, then a worked example with exact numbers. Use the example values as test data, or use the companion Excel calculator to check any order you place.

**Rounding used in all examples:** every money value is rounded to 2 decimals, half up (3.915 → 3.92), at the step where it is produced. Where a split leaves a penny over, the hotel payout takes it.

#### Fixed rates

| Setting | Value | Charged on | Rule |
|---|---|---|---|
| Gateway fee | 3.5% + £0.10 per payment | Money the gateway (Repayd) actually received | Always borne by the hotel; never refunded |
| Ryse fee | 4% | Item Base Price | Taken when the order is placed; never given back on a refund |
| Expiry split | 70% hotel / 30% Ryse | Unused treasury of an expired voucher (offline: unused Item Base Price) | Written as VoucherPayouts rows; no money moves at expiry |
| Tax setting | Inclusive or exclusive, one per store | Item price and shipping | Shipping follows the same switch; there is no separate shipping switch |
| Service charge default | % or fixed, store-wide | Price before discount, per unit | Products off, service vouchers on, monetary vouchers off; admin can switch per item |

#### Core money terms and formulas

| Term | Formula | Notes |
|---|---|---|
| Service charge (SC) | SC % × price before discount (or fixed amount), per unit | Never doubled by quantity on one row |
| Item Base Price | price after discount + SC | Excludes tax. Drives the Ryse fee |
| Tax on item (exclusive) | tax rate × Item Base Price | Tax is on price + SC |
| Tax on item (inclusive) | price − price ÷ (1 + rate) | Item Base Price = price − tax |
| Tax on shipment | tax rate × shipment (exclusive) or shipment − shipment ÷ (1 + rate) (inclusive) | Shipping is taxed and follows the store switch |
| Item Gross | Item Base Price + tax on item + shipment + tax on shipment | Also the payout row's Item Total, for this item only |
| Order Gross | Σ Item Gross of all items | What the customer owes |
| Card money received | Order Gross − voucher amount used − offline amount | The only money that reaches the gateway |
| Collected by Ryse (item) | card money received × Item Gross ÷ Order Gross | 0 for offline and complimentary |
| Gateway fee (order) | 3.5% × card money received + £0.10 | £0 when card money is £0 |
| Gateway fee share (item) | gateway fee × item collected ÷ card money received | By value, never an even split |
| Ryse fee (item) | 4% × Item Base Price | 0 for complimentary only |
| Treasury | Voucher money Ryse holds for the hotel until redeemed or expired | See Voucher sales |
| Hotel payout (row) | What the hotel gets for that row | Can be negative |

### Product orders

A product's hotel payout is final at order time: its share of the money collected, less its share of the gateway fee and the 4% Ryse fee.

```text
Hotel payout = Item collected + Shipment collected - Gateway fee share - 0.04 × Item Base Price
```

#### Steps the system must follow

1. Create one payout row per order item, and one per unit when quantity is more than 1.
2. Store on each row: Item Base Price, tax on item, shipment, tax on shipment, and Item Total = the sum of those four for this item only (not the whole order).
3. Collected by Ryse = card money received × Item Gross ÷ Order Gross.
4. Gateway fee share = gateway fee × item collected ÷ card money received. When a split leaves a penny over, the hotel payout takes it.
5. Ryse fee = 4% × Item Base Price.
6. Hotel payout = collected − gateway fee share − Ryse fee.

#### Worked examples

| # | Case | Inputs | Item Base | Tax item | Ship + tax | Collected | Gateway fee | Ryse fee | Hotel payout |
|---|---|---|---|---|---|---|---|---|---|
| P1 | Doc example: exclusive, 10% tax, shipping not taxed | £100, ship £10 | £100.00 | £10.00 | £10.00 | £120.00 | 3.5% × 120 + 0.10 = £4.30 | £4.00 | 120 − 4.30 − 4.00 = £111.70 |
| P2 | Exclusive, 10% tax, shipping taxed (correct rule) | £100, ship £10 | £100.00 | £10.00 | £10 + £1 = £11.00 | £121.00 | 3.5% × 121 + 0.10 = £4.34 | £4.00 | 121 − 4.34 − 4.00 = £112.66 |
| P3 | Inclusive, 20% tax | Listed £120, no ship | 120 ÷ 1.2 = £100.00 | £20.00 | £0 | £120.00 | £4.30 | £4.00 | £111.70 |
| P4 | Pickup, exclusive 10% | £100 | £100.00 | £10.00 | £0 | £110.00 | 3.5% × 110 + 0.10 = £3.95 | £4.00 | 110 − 3.95 − 4.00 = £102.05 |
| P5 | Promo 20% off, exclusive 10%, pickup | £100 list | £80.00 | £8.00 | £0 | £88.00 | 3.5% × 88 + 0.10 = £3.18 | £3.20 | 88 − 3.18 − 3.20 = £81.62 |
| P6 | Special price £90, exclusive 10%, pickup | £100 list, sells £90 | £90.00 | £9.00 | £0 | £99.00 | 3.5% × 99 + 0.10 = £3.57 | £3.60 | 99 − 3.57 − 3.60 = £91.83 |

#### Multi-item order: proration by value (P7)

Item A £100 and Item B £50, exclusive 10% tax, pickup, one card payment.

| Row | Item Gross | Collected (÷ 165) | Gateway share | Ryse fee | Hotel payout |
|---|---|---|---|---|---|
| A | £110.00 | £110.00 | 5.88 × 110 ÷ 165 = £3.92 | £4.00 | £102.08 |
| B | £55.00 | £55.00 | 5.88 × 55 ÷ 165 = £1.96 | £2.00 | £51.04 |
| Order | £165.00 | £165.00 | 3.5% × 165 + 0.10 = 5.875 → £5.88 | £6.00 | £153.12 |

Check: shares add up to the order gateway fee (3.92 + 1.96 = 5.88), and row payouts add up to the order total. An even split (£2.94 each) is staging bug 8.

#### Penny left over (P8)

Three items at £10, no tax, pickup: gateway fee = 3.5% × 30 + 0.10 = £1.15; each share = 0.3833. Rounded shares are 0.38 + 0.38 + 0.38 = 1.14, leaving £0.01. Total hotel payout must still be 30 − 1.15 − 1.20 = **£27.65**, so one row carries a £0.39 share: rows £9.22, £9.22, £9.21.

#### Quantity more than 1 (P9)

Quantity 2 of a £100 item (exclusive 10%, pickup) = 2 rows of £110 Item Gross. Order gateway = 3.5% × 220 + 0.10 = £7.80, so £3.90 per row; each row payout = 110 − 3.90 − 4.00 = **£102.10**.

**Staging today:** gateway fee split evenly per row (bug 8); Item Total shows the whole order's total; store 1036 does not tax shipping.

### Service charge

Service charge is part of the item's price: it sits inside Item Base Price, is taxed, and follows the item through payout, Ryse fee, treasury and refunds.

| Rule | Formula / behaviour |
|---|---|
| Default | Products off; service vouchers (spa, set lunch) on; monetary vouchers off. Admin can switch per item. Store-wide value: % or fixed |
| Amount | SC % × price before discount or promo, per unit. Quantity 2 = two rows, each with one unit's SC |
| Item Base Price | price after discount + SC |
| Tax | tax rate × (price after discount + SC) |
| Ryse fee | 4% × (price after discount + SC) |
| Payout row | No separate SC field; it sits inside Item Base Price |
| Products | Hotel gets the SC at order time, inside its payout |
| Vouchers | Face value = price before SC and tax. SC goes into treasury and reaches the hotel on redemption |
| Refunds | SC is returned with the item; Ryse keeps its 4% |

#### Worked examples

| # | Case | Item Base | Tax | Collected | Gateway fee | Ryse fee | Result |
|---|---|---|---|---|---|---|---|
| SC1 | Doc example: £100 product, 10% SC, 10% tax, £10 shipping (untaxed) | 100 + 10 = £110.00 | £11.00 | 110 + 11 + 10 = £131.00 | 3.5% × 131 + 0.10 = £4.69 | £4.40 | Hotel payout 131 − 4.69 − 4.40 = £121.91 |
| SC2 | £100 product, 10% SC, 20% promo, 10% tax, pickup | 80 + 10 (SC on £100) = £90.00 | £9.00 | £99.00 | £3.57 | £3.60 | Hotel payout £91.83 |
| SC3 | £50 product × 2, 10% SC, 10% tax, pickup | £55.00 per row | £5.50 per row | £60.50 per row (£121 order) | 3.5% × 121 + 0.10 = £4.34 → £2.17 per row | £2.20 per row | Hotel payout £56.13 per row |
| SC4 | £100 spa voucher, 10% SC, 10% tax, card | £110.00 | £11.00 | £121.00 | 3.5% × 121 + 0.10 = £4.34 | £4.40 | Face value £100; treasury 121 − 4.34 − 4.40 = £112.26; order row payout £0 |

**Staging today (SC1):** Item Base £100, tax £10, Ryse fee £4.00, payout £111.70, so £11 of each such order goes to nobody (order P-2DQU-470689). Also seen: SC doubled at quantity 2 (N2); admin orders adding SC to items that have it off (N6).

### Voucher sales

Selling a voucher pays the hotel nothing yet: the gateway fee and the 4% Ryse fee come out of the money received, and the rest goes into treasury.

```text
Treasury (card) = Voucher collected - Gateway fee share - 0.04 × Item Base Price
```

| Field | Formula / rule |
|---|---|
| Face value (Base Value, starting balance) | Voucher price before tax and SC (agreed 11 Nov). What the customer can spend. Stays the full price even with a discount |
| Item Base Price | Price after discount + SC |
| Ryse fee | 4% × Item Base Price |
| Treasury credit (card) | Collected − gateway fee share − Ryse fee. Tax and SC stay inside treasury and are paid out on redemption |
| Order row hotel payout (card) | £0: the fee is deducted before treasury is set (Settlement Report ORD-340: treasury £465, payout £0) |
| Treasury (offline) | £0: the hotel already holds the money |
| Order row hotel payout (offline) | −Ryse fee; the fee goes to that period's Ryse Payout (agreed 23 Nov) |
| Complimentary | No Ryse fee, no payout, treasury £0; ledger row "Comp Voucher Issued" |
| Quantity more than 1 | One voucher and one ledger "Issued" row per unit, each with its own treasury and its own gateway fee share |
| Monetary (cash) voucher | No tax and no SC by default; store may switch tax on as an exception |
| Shipment | None on vouchers today |

#### Voucher ledger "Issued" row — expected values

| Column | Expected |
|---|---|
| Treasury credit | As formula above |
| Base value / Current balance / Remaining balance | Face value |
| Redeemed / Expiry amount | £0 |
| Payout | £0 |
| Outcome | Send to Treasury |

#### Worked examples

| # | Case | Collected | Gateway fee | Ryse fee | Treasury | Face value | Order row payout | Ryse Payout |
|---|---|---|---|---|---|---|---|---|
| V1 | Doc: £150 monetary voucher, card | £150.00 | 3.5% × 150 + 0.10 = £5.35 | £6.00 | 150 − 5.35 − 6 = £138.65 | £150 | £0 | £0 |
| V2 | £100 voucher, tax 9% exclusive, card | £109.00 | 3.5% × 109 + 0.10 = £3.92 | £4.00 | 109 − 3.92 − 4 = £101.08 | £100 | £0 | £0 |
| V3 | £100 voucher, offline | £0 | £0 | £4.00 | £0 | £100 | −£4.00 | +£4.00 |
| V4 | £100 complimentary voucher | £0 | £0 | £0 | £0 | £100 | £0 | £0 |
| V5 | £100 voucher, 20% off, no tax, card | £80.00 | 3.5% × 80 + 0.10 = £2.90 | 4% × 80 = £3.20 | 80 − 2.90 − 3.20 = £73.90 | £100 | £0 | £0 |
| V6 | Doc: 3 × £50 vouchers, one £150 card payment | £50.00 each | £5.35 split by value = £1.78 each | £2.00 each | 50 − 1.78 − 2 = £46.22 each | £50 each | £0 | £0 |
| V7 | £100 spa voucher, 10% SC, 10% tax, card | £121.00 | £4.34 | £4.40 | £112.26 | £100 | £0 | £0 |

V6 note: 1.78 × 3 = 5.34, so one voucher carries the leftover penny (£1.79 share, treasury £46.21) for the order to reconcile. **Staging today:** £49.41 per voucher because the gateway fee is not split per voucher (N5).

### Redemption, expiry and reinstatement

Each redemption releases treasury to the hotel in proportion to the face value used; at expiry the rest of the treasury is split 70% hotel / 30% Ryse.

Every event is a ledger row on the voucher: **Issued, Redeemed, Expired, Reinstated, Cancelled** (plus Comp Voucher Issued). Each row shows treasury movement, balance left and payout.

#### Redemption

```text
Redemption payout = (Amount redeemed ÷ Face value) × Original treasury
```

- Treasury after = treasury before − redemption payout.
- Balance after = balance before − amount redeemed.
- More than the balance is refused. A single-use voucher must be redeemed in full.
- Offline-paid and complimentary vouchers: Redeemed row kept for balance, payout £0.
- The last redemption that empties the balance releases all remaining treasury, so redemptions always add up to the original treasury.

| # | Voucher | Redeem | Calculation | Payout | Treasury left | Balance left |
|---|---|---|---|---|---|---|
| R1 | Doc: face £150, treasury £113.27 | £25 | 25 ÷ 150 × 113.27 | £18.88 | £94.39 | £125 |
| R2 | V1: face £150, treasury £138.65 | £150 (full) | 150 ÷ 150 × 138.65 | £138.65 | £0 | £0 |
| R3a | V1 | £50 | 50 ÷ 150 × 138.65 = 46.217 | £46.22 | £92.43 | £100 |
| R3b | V1 after R3a | £100 (rest) | 100 ÷ 150 × 138.65 = 92.433 | £92.43 | £0 | £0 |
| R4 | V2: face £100, treasury £101.08 | £25 | 25 ÷ 100 × 101.08 | £25.27 | £75.81 | £75 |
| R5 | V3 offline, face £100 | £40 | Treasury is 0 | £0 | £0 | £60 |
| R6 | V1, balance £150 | £160 | Over balance | Refused | unchanged | unchanged |

#### Expiry (daily job)

```text
Ryse share = 0.30 × Treasury left; Hotel share = Treasury left - Ryse share
```

- Runs once a voucher passes its end date. Writes VoucherPayouts rows only (payment_mode = Ryse for online, Offline for offline). **No money moves in Repayd at expiry**; Ryse's share is settled in the payout cycle.
- Hotel share goes to Voucher Payout; Ryse share goes to Ryse Payout.
- Running the job again must not add rows.
- Offline voucher: Ryse share = 30% × unused part of the Item Base Price, settled from a later hotel payout.
- Complimentary: Expired row for balance tracking, no payout, no split.
- Expired vouchers cannot be redeemed or refunded.

| # | Case | Treasury (or base) left | Hotel 70% | Ryse 30% | Treasury after |
|---|---|---|---|---|---|
| E1 | Doc: R1 voucher, £125 unused | £94.39 | £66.07 | £28.32 | £0 |
| E2 | V2 never used | £101.08 | £70.76 | £30.32 | £0 |
| E3 | V2 after R4 (£75 unused) | £75.81 | £53.07 | £22.74 | £0 |
| E4 | V3 offline £100, never used | Base £100 unused | — (hotel holds cash) | £30.00 (Offline) | £0 |
| E5 | V3 offline after R5 (£60 unused) | Base £60 unused | — | £18.00 (Offline) | £0 |
| E6 | V4 complimentary | £0 | £0 | £0 | £0 |

Rounding assumption: Ryse share is rounded, and the hotel share is the remainder, which matches the doc's E1 (28.32 + 66.07 = 94.39).

#### Reinstatement (after full or partial expiry)

Reversal rows undo the split in the period of the reinstatement (agreed 20 Nov); the expiry period is not changed.

| Step | What happens | Doc Example 4 (E1 reinstated) |
|---|---|---|
| 1 | Negative hotel reversal row → Voucher Payout | −£66.07 |
| 2 | Negative Ryse reversal row → Ryse Payout | −£28.32 |
| 3 | Repayd transfer Ryse channel → hotel pay-in; then ryse_status = Settled | £28.32 |
| 4 | Period's hotel payout is £66.07 lower, so that money stays in pay-in | £66.07 |
| 5 | Treasury and balance restored | Treasury £94.39, balance £125 |

A later redemption pays as normal: redeeming the £125 pays 125 ÷ 150 × 113.27 = **£94.39**.

#### Cancelling an unused voucher

Customer is refunded from treasury; hotel bears the gateway fee; Ryse keeps its fee. Hotel row = −(amount refunded − treasury reversed). V1 cancelled in full: −(150 − 138.65) = **−£11.35** (= £5.35 gateway + £6 Ryse fee). Ledger row: Cancelled.

**Staging today:** no voucher has expired since 11 Nov; 1-day vouchers stay Active and redeemable; summary tiles stay at £0. Expiry and summary jobs are not running (N9).

### Order types and payment modes

How an order was paid only changes what Ryse collected; the 4% Ryse fee is charged on every paid order type.

| Order type | How it is paid | Payout effect | Staging today |
|---|---|---|---|
| Storefront | Card via Repayd | As in Product orders and Voucher sales | Checkout sometimes stalls with no message (N8); customer sign-in fails silently |
| Admin standard | Payment link emailed to customer, card | Same as storefront: product payout as P1– P9; voucher treasury = collected − gateway − fee, order row £0 | Adds SC to items without it (N6) |
| Admin offline | Hotel takes money; finance enters bank reference and approves | Collected 0, gateway 0, hotel payout = −Ryse fee (goes to Ryse Payout); voucher treasury 0 | Works |
| Complimentary | Nothing paid; vouchers only; staff approval with reviewer note | No Ryse fee, no payout, treasury 0; ledger "Comp Voucher Issued". Product cannot be added. Rejection → order Rejected, no payout rows | Works; Approved before Confirmed expected. Rejection leaves Pending with a row (N4) |
| Bulk | Cart from a CSV, then card, link or offline | Same as a multi-item order. A bad SKU or quantity rejects the whole upload | Works |
| Paid with a voucher | Voucher code at storefront checkout or admin payment panel | See below | Storefront 401 on confirm (bug 3); admin 400 on payment (N1) |

#### Paying with a voucher

- The voucher used gets a **Redeemed** row; its treasury pays the hotel as in Redemption.
- The new order's Collected by Ryse = **card part only**, split across items by Item Gross ÷ Order Gross. The gateway fee is charged only on the card part and split the same way.
- Ryse fee is still 4% of each item's **full** Item Base Price, so a fully voucher-paid item shows a negative hotel payout.
- Buying a voucher with another voucher: the voucher used is redeemed; the new voucher is issued with treasury = its card collected − gateway share − Ryse fee.

| # | Case | Card part | Gateway fee | Ryse fee | New order row payout | Voucher redemption (Voucher Payout) | Ryse Payout |
|---|---|---|---|---|---|---|---|
| PV1 | Doc Example 2: £120 order (base £100), £50 voucher (treasury £46.15), rest £70 card | £70.00 | 3.5% × 70 + 0.10 = £2.55 | £4.00 | 70 − 2.55 − 4 = £63.45 | £46.15 | £0 |
| PV2 | Same, rest £70 offline | £0 | £0 | £4.00 | −£4.00 (counted £0 in Order Payout) | £46.15 | £4.00 |
| PV3 | £100 product (pickup, no tax) fully paid by a £100 voucher with treasury £92.40 | £0 | £0 | £4.00 | −£4.00 | £92.40 | £4.00 |
| PV4 | P7 order (A £110, B £55 gross) — £65 by voucher, £100 by card | A 100 × 110 ÷ 165 = £66.67; B £33.33 | £3.60 → A £2.40, B £1.20 | A £4, B £2 | A £60.27, B £30.13 | Per that voucher's treasury | £0 |
| PV5 | New £100 voucher (no tax): £30 from an old voucher (face £50, treasury £46.15), £70 card | £70.00 | £2.55 | £4.00 | £0; new voucher treasury 70 − 2.55 − 4 = £63.45, face £100 | Old voucher: 30 ÷ 50 × 46.15 = £27.69 | £0 |

PV3 treasury: a £100 card voucher (no tax) has treasury 100 − 3.60 − 4.00 = £92.40, and redeeming its full £100 releases all of it.

**Settlement Report example (in the source doc):** £832 basket, £150 by voucher, £682 by card, gateway fee £20.46 split across 3 items. Note that 3.5% × 682 + 0.10 = £23.97, not £20.46 — confirm with the PO (see Open questions).

### Ryse fee: deducted at capture vs not deducted

The Ryse fee is deducted at capture up to the card money left after the item's gateway fee share; whatever is left over goes to Ryse Payout. One rule covers every payment type and never looks at whether the row is negative.

```text
Deducted = min(Ryse fee, collected_by_ryse - gateway_fee)
```

```text
Not deducted = max(0, Ryse fee - Deducted)
```

- Uses only the row's existing columns (collected_by_ryse = amount actually received; gateway_fee). No new column on the order item payout table.
- Refund rows give £0 (a refund is not a fee).
- Not-deducted fee is **added back** to Order Payout and **added** to Ryse Payout, so the hotel is not charged twice.

| # | How the item is paid | Card money for the item | Deducted at capture | To Ryse Payout |
|---|---|---|---|---|
| F1 | Card (product or voucher), e.g. P1 | £120 − £4.30 = £115.70 | Full £4.00 | £0 |
| F2 | Voucher + card covering the fee, e.g. PV1 | £70 − £2.55 = £67.45 | Full £4.00 | £0 |
| F3 | Doc: base £500 (fee £20), £490 voucher + £10 card | £10 − (3.5% × 10 + 0.10 = £0.45) = £9.55 | £9.55 | £10.45 |
| F4 | Offline, or voucher + offline, e.g. V3, PV2 | £0 | £0 | Full fee (£4.00) |
| F5 | Fully by voucher, e.g. PV3 | £0 | £0 | Full fee (£4.00) |
| F6 | Refund row | — | — | £0 |
| F7 | Complimentary | — | No fee | £0 |

F3's order row hotel payout = 10 − 0.45 − 20 = −£10.45; in the summary Order Payout counts −10.45 + 10.45 = £0 and Ryse Payout counts £10.45.

### Refunds and cancellations

A refund adds a negative row for the hotel; the hotel bears the gateway fee and Ryse never gives back its 4%.

| Rule | Formula / behaviour |
|---|---|
| Who decides | Property operations person picks the amount |
| Maximum | What the customer paid for the item, applied to all refunds on the item together. Anything above is refused |
| Options on screen | Full Amount · Exclude Shipment · Custom Amount |
| Product refund row | hotel payout = −amount refunded to customer |
| Unused voucher refund row | hotel payout = −(amount refunded − treasury reversed); voucher Cancelled |
| Partly redeemed voucher | Cannot be refunded |
| Expired voucher | Cannot be refunded |
| Order partly paid by voucher | Only the card part is refunded; the voucher used is not reinstated |
| Offline order | Hotel refunds the customer itself; payout row keeps −Ryse fee |
| One item of a multi-item order | Only that item's row changes |
| Unpaid order cancelled | Status Cancelled, no payout rows, payment link stops working |
| Chargebacks / disputes | Nothing on the Ryse side |
| Refund date | Refund row belongs to the period of the refund date, never the original order's period |

#### Worked examples

| # | Case | Refund | Refund row | Hotel net for the item |
|---|---|---|---|---|
| RF1 | P1 full amount | £120 | −£120.00 | 111.70 − 120 = −£8.30 (gateway £4.30 + fee £4) |
| RF2 | P1 Exclude Shipment | £110 | −£110.00 | £1.70 |
| RF3 | P1 custom £50, then custom £80 | £50 ok; £80 refused (50 + 80 > 120). Max left £70 | −£50.00 | £61.70 |
| RF4 | V1 unused, full | £150; treasury reversed £138.65 | −(150 − 138.65) = −£11.35 | −£11.35; voucher Cancelled |
| RF5 | V2 unused, full | £109; treasury reversed £101.08 | −(109 − 101.08) = −£7.92 | −£7.92 |
| RF6 | V1 after R3a (partly redeemed) | — | Refused | — |
| RF7 | Expired voucher (E2) | — | Refused | — |
| RF8 | PV1 (£50 voucher + £70 card) | Max £70 (card part) | −£70.00 | 63.45 − 70 = −£6.55; voucher not reinstated |
| RF9 | Offline P1-type order | Hotel refunds customer directly | Row stays − £4.00 | −£4.00 |
| RF10 | P7 refund item B only | £55 | B: −£55.00; A unchanged £102.08 | B: 51.04 − 55 = − £3.96 |
| RF11 | Unpaid order cancelled | — | No rows | Payment link must fail |

**Staging today:** product refunds create no refund row (N3); a cancelled unpaid order stays Pending Payment and its link still takes £120 (N7); over-maximum check was missing earlier (bug 11).

### Statuses, jobs, money flow and access

Card money lands in the hotel's pay-in account; the Ryse fee moves out at once, treasury stays until redemption or expiry, and the rest is swept to the hotel on a schedule.

#### Money flow (card payment)

| From | To | What | When |
|---|---|---|---|
| Customer | Hotel pay-in (Repayd) | All card money | At payment |
| Pay-in | Repayd gateway | 3.5% + £0.10 | At payment |
| Pay-in | Ryse payout channel | 4% Ryse fee (as much as card money covers) | At once |
| Pay-in | Treasury (held) | Voucher sale money | Until redeemed or expired |
| Treasury | Hotel payout channel | Redemptions + 70% at expiry | Via payout cycle |
| Pay-in | Hotel payout channel → hotel bank | Product money, swept | Hotel's payout frequency |
| Pay-in | Ryse payout channel | 30% expiry share, not-deducted fees | Next payout cycle, Ryse first |
| Pay-in | Customer | Refunds | Debited at once (can take pay-in below 0) |

Offline orders skip this flow.

#### Statuses

| Object | Flow | Payout rows? |
|---|---|---|
| Order (online or offline) | Pending Payment → Confirmed (paid) | Rows on Confirmed |
| Order failed | Pending Payment → Failed | None |
| Complimentary order | Pending Approval → Approved → Confirmed; or → Rejected | Ledger only; none if Rejected |
| Order ended | Cancelled or Rejected | None |
| Voucher item | Pending Issuance → Voucher Issued | Ledger Issued row |
| Product item | To Be Shipped → Shipped (pickup or delivery recorded) | — |
| Payout summary | status (hotel) and ryse_status: Pending → Settled, each independently | — |

#### Scheduled jobs

- **Expiry job:** daily; expires vouchers past their end date; writes the 70/30 rows once (idempotent).
- **Summary job:** on each hotel's payout frequency (weekly, biweekly, monthly); one PayoutSummary per hotel per period; fills the Payouts tiles. **Tiles must equal the sum of the rows for the period.**
- **Sweep:** pay-in → hotel payout channel → hotel bank at the configured frequency, after pending Ryse payouts are settled in full, oldest first. A negative or below-minimum hotel payout stays Pending and is covered first next cycle.

#### Access and export

| User | Sees |
|---|---|
| Hotel user | Own hotel's payout rows and summary; not the Ryse Payout column. Ryse's own rows (30% expiry and reversals) — open question. Ryse Payout Status — open question |
| Ryse finance | Everything: Order Payout, Voucher Payout, Ryse Payout, Net / Hotel Payout, Hotel Payout Status, Ryse Payout Status |

Export: the Payouts CSV must match the rows and totals on screen.

### Payout summary and payout cycle

One summary row per hotel per payout period is built once from the rows dated in that period and never changed; the payout cycle then settles Ryse first, then the hotel.

#### Which rows fall in a period

| Row | Dated by |
|---|---|
| Order item payout row | Payment date (order Confirmed) |
| Refund row | Refund date |
| Redemption, expiry, reinstatement ledger rows | Day they happen |

Only this period's rows count: no running balance, and closed periods never reopen. Earlier pending amounts stay on their own summaries (found by status = Pending or ryse_status = Pending).

#### Summary fields

| Field | Formula | Can be negative? |
|---|---|---|
| Order Payout | Σ hotel_payout of order and refund rows + Σ not-deducted fee per order row | Yes, from refunds |
| Voucher Payout | Σ redemption payouts + Σ 70% expiry hotel shares + Σ their reinstatement reversals | Yes, from reinstatements |
| Ryse Payout | Σ not-deducted fees + Σ 30% expiry Ryse shares (online and offline) + Σ their reversals | Only from reinstatements |
| Hotel payout (net) | Order Payout + Voucher Payout | Yes; stored as is, never set to £0 |

Saved with status = Pending and ryse_status = Pending.

#### Payout cycle

1. **Available** = period hotel payout + period online expiry Ryse shares (money already in pay-in), only if positive.
2. **Ryse first:** settle pending Ryse payouts oldest first, each in full only. Stop at the first that can't be covered; the rest stay Pending. Never covered → invoiced to the hotel (agreed 23 Nov).
3. **Move, then mark:** Repayd transfer pay-in → Ryse channel; only then ryse_status = Settled with date and ryse_settlement_reference.
4. **Then the hotel:** what is left + hotel payouts of earlier Hotel-Pending periods, oldest first.
5. **Minimum payout:** if the total ≥ hotel's minimum, pay it and mark every included period Settled; otherwise all stay Pending.

No transfer may take pay-in below zero; nothing is settled in part. Only a refund can take pay-in below zero. A negative Ryse payout (reinstatement) is Settled only when money moves Ryse channel → pay-in; it is not netted into the next hotel payout (changed 23 Nov). Any status pair is valid, e.g. Hotel Pending + Ryse Settled.

#### Example 1: one period with every kind of row

| Event | Row hotel_payout | Order Payout | Voucher Payout | Ryse Payout |
|---|---|---|---|---|
| Card product £120 (P1) | £111.70 | +£111.70 |  |  |
| Offline order, base £100 | −£4.00 | £0 (−4 + 4 added back) |  | +£4.00 |
| Card voucher sale £150 (V1) | £0 | £0 |  |  |
| Refund of an earlier £120 card order | −£120.00 | −£120.00 |  |  |
| Online voucher expires, £94.39 unused (E1) |  |  | +£66.07 | +£28.32 |
| Totals |  | −£8.30 | £66.07 | £32.32 |

Hotel payout = −8.30 + 66.07 = **£57.77**.

| Cycle step | Calculation | Result |
|---|---|---|
| Available | 57.77 + 28.32 | £86.09 |
| Settle Ryse | £32.32 fits in full | ryse_status Settled |
| Pay hotel | 86.09 − 32.32 | £53.77; status Settled if ≥ minimum |

The hotel receives £4 less than £57.77: the offline fee whose cash it already holds.

#### Example 2: order paid partly with a voucher

See PV1 and PV2 in Order types: card rest → Order Payout £63.45, Voucher Payout £46.15, Ryse Payout £0; offline rest → Order Payout £0, Voucher Payout £46.15, Ryse Payout £4.00.

#### Example 3: a negative period carried into the next

|  | Period 2 | Period 3 |
|---|---|---|
| Rows | £70 refund; offline order fee £4 | £200 card sales |
| Hotel payout of period | −£70 | £200 |
| Ryse Payout of period | £4 | £0 |
| Pay-in before cycle | −£70 (refund debited at once) | −70 + 200 = £130 |
| Ryse settled | Nothing (can't cover £4) | £4 for P2, in full |
| Paid to hotel | £0 | 130 − 4 = £126 (P2 −70 + P3 200) |
| Pay-in after | −£70 | £0 |
| Statuses after | P2: hotel Pending, Ryse Pending | P2 and P3 hotel Settled; P2 Ryse Settled |

#### Example 4: reinstated voucher (negative Ryse payout)

E1's voucher is reinstated in period 2: Voucher Payout −£66.07, Ryse Payout −£28.32; Ryse transfers £28.32 back to pay-in; period 2's hotel payout is £66.07 lower; pay-in again holds the full £94.39 treasury. Period 1 is not changed.

#### Changes to the voucher-expiry LLD (agreed 20 Nov)

| LLD said | Agreed |
|---|---|
| ryse_payout holds only the expiry Ryse share | Also holds the not-deducted Ryse fee |
| No negative payout values | Hotel payout negative from refunds/reversals; Ryse payout negative only from reinstatement reversals |
| Hotel Settled with Ryse Pending or Settled | Hotel can also be Pending (negative or below minimum) |
| Available hotel payout undefined | Ryse first from this period's pay-in money, then the rest + earlier Hotel-Pending periods, if ≥ minimum |
| Only Ryse status fields | Existing status, settlement_date, settlement_reference are the hotel's; LLD adds only ryse_ fields |

### Test checklist and open questions

Run each example above end to end and tick it off; the companion Excel workbook recalculates every expected value from your own inputs and flags mismatches.

#### Checklist

- [ ] Product: P1–P9 (exclusive, inclusive, taxed shipping, pickup, promo, special price, multi-item proration, penny, quantity)
- [ ] Service charge: SC1–SC4 (incl. discount base, quantity, voucher face value)
- [ ] Voucher sale: V1–V7 (card, taxed, offline, complimentary, discount, quantity, service voucher)
- [ ] Redemption: R1–R6 (partial, full, multi-step, offline, over-balance refused)
- [ ] Expiry: E1–E6 (online, partial, offline, complimentary, job rerun adds no rows, no Repayd movement)
- [ ] Reinstatement: reversal rows in current period, Ryse transfer back, past period unchanged
- [ ] Paying with a voucher: PV1–PV5
- [ ] Fee deducted vs not deducted: F1–F7, no double charge
- [ ] Refunds: RF1–RF11 (cumulative maximum, Exclude Shipment, voucher refusals, multi-item)
- [ ] Statuses: Failed creates no rows; complimentary approval flow; Cancelled link stops working
- [ ] Summary: four fields per Example 1; tiles = sum of rows; CSV = screen
- [ ] Cycle: Ryse oldest first, full only, stop rule; negative period carried (Example 3); minimum payout; reinstatement (Example 4)
- [ ] Access: hotel screen without Ryse Payout column; Ryse admin shows both status columns
- [ ] Regression of testing IDs: VL-04 to VL-09 (expiry rows with payment_mode, no Repayd movement), RP-06, RP-08, RP-10 replaced by pending rules

#### Open questions for the PO

1. **Settlement Report gateway fee:** £682 card should give 3.5% × 682 + 0.10 = £23.97, but the report shows £20.46. Which is right?
2. **Penny rule:** which row absorbs the leftover penny in a gateway split (assumed: one row, so totals reconcile), and in the 70/30 split (assumed: Ryse rounded, hotel takes remainder)?
3. **Rounding:** is the order gateway fee rounded before splitting (assumed yes)?
4. **Shipment in multi-item orders:** how is an order-level shipment assigned to each item's Item Gross?
5. **Offline voucher expiry:** is a hotel 70% row written at all, and for what amount?
6. **Inclusive store with service charge:** is the SC inside the listed inclusive price or added on top?
7. **Partial refund of an unused voucher (Custom Amount):** how much treasury is reversed, and does the voucher stay active?
8. **Hotel visibility:** can hotel users see Ryse's expiry rows and the Ryse Payout Status column?

## Part 3: Payout Flow – pass cases not correct

Dec 23, 2026 · TechLeads

22 of the 41 test cases marked Pass in Payout Flow (2).xlsx are not correct: 10 incorrect, 5 partly correct and 7 not verifiable or not run.

Checked against the Ryse API (staging, org 1193), Repayd and “Ryse payouts – how it should work”. Two corrections to that document apply: no Ryse fee on the part paid by voucher, and the Ryse fee is returned on refunds. The gateway fee rate was not judged.

### Cases

| Case | Test case | Status | What is wrong |
|---|---|---|---|
| TC-020 | Quantity 3: one voucher and treasury each | Incorrect | Leftover gateway penny not applied: shares 0.98 × 3 = 2.94 against a 2.95 fee, so treasury 47.02 × 3 = 141.06 against 141.05 held. Same on new order NHP-4IZE-605845. |
| TC-023 | Complimentary order rejected | Incorrect | Rejected order still creates a payout row (NHP-4IZE-383102), now with £9 tax on a free item. Status is 25 (cancelled), not Rejected. |
| TC-029 | Second redemption empties the balance | Incorrect | Payout 94.03 is right, but the Redeemed row shows balance left 50 instead of 0. Treasury closes at −0.0000025, not 0.00. |
| TC-032 | Redeem exactly the balance | Incorrect | Payout 70.50 is right, but the Redeemed row shows balance left 25 instead of 0. |
| TC-033 | Single-use voucher must be redeemed in full | Incorrect | Single-use voucher 13375 (Set Lunch) was redeemed in two parts, £60 then £40. No single-use setting exists; the dev note is about monetary vouchers, which this is not. |
| TC-037 | Three partial redemptions | Incorrect | Payouts 28.21 / 65.82 / 47.02 are right, but balance left shows 120 / 80 / 100 instead of 120 / 50 / 0. Treasury balances are stored unrounded. |
| TC-050 | Product paid by voucher + offline | Incorrect | The voucher used gets no Redeemed row, so the hotel never receives its treasury (NHP-4IZE-247273). Ryse fee 3.08 is right; order header still shows 4.84. |
| TC-054 | Buy a voucher with another voucher + card | Incorrect | Collected shows 40 but Repayd took £70, so the new voucher’s treasury is 35.77 instead of 65.77. The voucher used (13365) gets no Redeemed row. Ryse fee 2.80 is right. |
| TC-073 | Refund of an offline order | Incorrect | Ryse fee not returned: no refund row, so the hotel keeps −4.00. No refund row on staging returns the Ryse fee. |
| TC-085 | Ryse fee moved to the Ryse payout channel | Incorrect | Repayd shows the fee moved for all 38 voucher card orders and none of 13 product card orders. Row notes are from a CSV export test; TC-084 is still Pending. |
| TC-018 | Voucher variant with a different price | Partly correct | Tax on service charge fixed (NHP-4IZE-607520). No variant was used, and the “redemption shows the purchase order ID” bug is not confirmed fixed. |
| TC-021 | Voucher paid offline | Partly correct | payment_mode now shows Offline (fixed). The −4.00 Ryse fee still appears on both the order row and the voucher Issued row: a possible £8 charge. |
| TC-022 | Complimentary voucher approved | Partly correct | Fee and payout 0 are right. Treasury stored as null, not 0; order header shows ryse_fee 4.00. |
| TC-026 | Complimentary order with 2 vouchers | Partly correct | Same as TC-022: treasury null, order header shows ryse_fee 8.00. |
| TC-056 | Voucher on admin payment panel | Partly correct | Amount cannot be lowered when the voucher covers the order; a typed amount is sometimes ignored. Orders paid this way get no Redeemed row. |
| TC-002 | Inclusive store, delivery taxed | Not verifiable | Needs a tax-inclusive store (Store B), which staging does not have. Notes say not executable; the order is the exclusive-store order. |
| TC-004 | Checkout tax display follows the store setting | Not verifiable | Store B half cannot be run. The row’s notes are TC-062’s shipment test. |
| TC-008 | Product with a fixed service charge | Not verifiable | A fixed-amount service charge is not a feature; notes say not executable. |
| TC-062 | Product item status flow | Not verifiable | Item status is not in the API. The row’s notes and order (NHP-3GEI-372162) belong to a settlement test; its evidence sits under TC-004. |
| TC-080 | Expired voucher cannot be refunded | Not verifiable | No notes or order ID. No expired voucher has a refund row, which agrees, but the attempt is not recorded. |
| TC-081 | Cancelled voucher cannot be redeemed | Not verifiable | No notes or order ID. No refunded voucher was redeemed afterwards, which agrees, but the attempt is not recorded. |
| TC-055 | Voucher code at storefront checkout | Not run | Notes say the storefront checkout was not run. |

## Part 4: Payout Flow Another markdown.xlsx

### Sheet: Test Cases

| Total | Pass | Fail | Pending |
|---|---|---|---|
| 95 | 41 | 30 | 24 |

The totals are formulas: `=COUNTA(A5:A99)`, `=COUNTIF(E5:E99,"Pass")`, `=COUNTIF(E5:E99,"Fail")` and `=COUNTIF(E5:E99,"Pending")`.

#### TC-001: Product, paid by card

- **Area:** Product – card
- **Test data:** Store A · 1 × PRD-01 (£100) · Delivery £10 · Card
- **Steps:**
  1. Place the order on the storefront and pay by card
  2. Admin > Payouts > Orders tab, search the order ID
- **Status:** Pass
- **Notes:** Checked against Formula & Test Reference (Product orders: Item Base = price after discount + SC; Tax = 10% x Item Base; Item Gross = base + tax + ship + ship tax; Collected = card x Item Gross / Order Gross; Ryse fee = 4% x Item Base; Hotel payout = Collected - gateway share - Ryse fee). Admin Standard order, card payment link, FEDEX EXPRESS delivery GBP 10 set on the product. 1 x PRD-01 GBP 100 + delivery 10. Row: Item Base 100, Tax 10, Item Total 110, Shipment 10 + tax 1 = 11, Item Total 121, Collected 121 (= amount paid) - all correct. Ryse fee 4% x 100 = 4.00. Payout 121 - 2.40 - 4.00 = 114.60 - matches row 114.60. Gateway: doc rate 3.5% + 0.10 = 4.34 (payout 112.66); system deducts 2.40 (1.9% + 0.10) - not failed on rate (per instruction). Gateway Fee column shows 2.18 = item share only (delivery share left out) while 2.40 is deducted - display issue, see Observations. Payment made through Credit Card (payment link).
- **Order ID / Unique ID:** NHP-3O4A-283534

#### TC-002: Inclusive store, delivery (shipping taxed)

- **Area:** Product – tax
- **Test data:** Store B · 1 × PRD-B1 · Delivery £12 incl. tax · Card
- **Steps:**
  1. Place the order and pay by card
  2. Admin > Payouts > Orders tab, search the order ID
- **Status:** Pass
- **Notes:** Not executable on staging: only one store (New Hotel Pen, tax exclusive 10%) is available for testing; no tax-inclusive store (Store B, 20%) or product PRD-B1 exists.
- **Order ID / Unique ID:** NHP-3O4A-283534

#### TC-003: Shipping is taxed in an exclusive store

- **Area:** Product – tax
- **Test data:** Store A · 1 × PRD-01 · Delivery £10 · Card
- **Steps:**
  1. Place the order
  2. Admin > Payouts > Orders tab, search the order ID
- **Status:** Pass
- **Notes:** Checked against Formula & Test Reference (Product orders: Item Base = price after discount + SC; Tax = 10% x Item Base; Item Gross = base + tax + ship + ship tax; Collected = card x Item Gross / Order Gross; Ryse fee = 4% x Item Base; Hotel payout = Collected - gateway share - Ryse fee). Admin Standard order, card payment link, FEDEX EXPRESS delivery GBP 10 set on the product. Same order as TC-001. Shipping tax in the exclusive store: Shipment 10, Tax on shipment 1.00 (10% x 10), Total shipment 11 - correct; included in Item Total 121 and Collected 121.
- **Order ID / Unique ID:** NHP-3O4A-283534

#### TC-004: Checkout tax display follows the store setting

- **Area:** Product – tax
- **Test data:** Store A (exclusive 10%) · 1 × PRD-01 · Delivery £10 | Store B (inclusive 20%) · 1 × PRD-B1 · Delivery £12
- **Steps:**
  1. Add PRD-01 to the Store A cart and go to checkout
  2. Check the price, tax and shipping lines
  3. Repeat in Store B with PRD-B1
- **Status:** Pass
- **Notes:** Paid delivery order NHP-3O4A-283534 (PRD-01). Fulfilment > Shipments > Create Shipment (tracking QA-TRK-TC062, provider Flat Rate) -> shipment ID 88, shipment status Shipped; order status In-Progress -> Shipped; Orders page 'Shipped Orders' tile 0 -> 1. Matches doc flow To Be Shipped -> Shipped. Note: the item View panel shows Shipment Tax GBP 0.00 while GBP 1.00 was charged; item Subtotal shows 120 vs order total 121 (shipping tax not in the item line).
- **Order ID / Unique ID:** NHP-3O4A-283534

#### TC-005: Service charge per unit at quantity 2

- **Area:** Product – service charge
- **Test data:** Store A · 2 × PRD-05 · Delivery £10 · Card
- **Steps:**
  1. Place the order
  2. Admin > Payouts > Orders tab, search the order ID
- **Status:** Fail
- **Notes:** Checked against Formula & Test Reference (Product orders: Item Base = price after discount + SC; Tax = 10% x Item Base; Item Gross = base + tax + ship + ship tax; Collected = card x Item Gross / Order Gross; Ryse fee = 4% x Item Base; Hotel payout = Collected - gateway share - Ryse fee). Admin Standard order, card payment link, FEDEX EXPRESS delivery GBP 10 set on the product. 2 x PRD-05 (SC on, store SC 5%; sheet says 10% - config 5% used). Quantity 2 is split into 2 order lines of qty 1. Order: subtotal 200, delivery 20 (10 per line), SC 10, tax 23, total 253. SC per unit OK: Item Base 105 on each row. FAIL: row Tax 10.00 - doc 10% x 105 = 10.50 (tax on SC missing); Item Total 115 vs 115.50; Item Total incl. delivery 126 vs 126.50; Collected 126 vs 126.50 (customer paid 253 = 2 x 126.50). Payout 126 - 2.45 - 4.20 = 119.35 per row (shown 119.35); expected 126.50 - 2.45/2.46 - 4.20 = 119.85 / 119.84. Gateway: doc rate 3.5% + 0.10 = 8.96 for the order (4.48 per row); system deducts 2.45 / 2.46 per row (1.9% + 0.10) - not failed on rate (per instruction). Gateway Fee column shows 2.23 = item share only (delivery share left out) while 2.45 / 2.46 per row is deducted - display issue, see Observations. Payment made through Credit Card (payment link).
- **Order ID / Unique ID:** NHP-3O4A-811824
- **Issues Found:** Calculation error - Tax, Subtotal

#### TC-006: No service charge on a product that has it off (admin order)

- **Area:** Product – service charge
- **Test data:** Store A · Admin standard order · 1 × PRD-01 (SC off) · Delivery £10 · Payment link
- **Steps:**
  1. Create the admin order
  2. Pay via the link
  3. Admin > Payouts > Orders tab, search the order ID
- **Status:** Pass
- **Notes:** Checked against Formula & Test Reference (Product orders: Item Base = price after discount + SC; Tax = 10% x Item Base; Item Gross = base + tax + ship + ship tax; Collected = card x Item Gross / Order Gross; Ryse fee = 4% x Item Base; Hotel payout = Collected - gateway share - Ryse fee). Admin Standard order, card payment link, FEDEX EXPRESS delivery GBP 10 set on the product. Same order as TC-001 (admin Standard order, PRD-01 with SC off, paid via payment link). Service Charge 0.00 on the order; row Item Base 100 (no SC) - correct. Payout 114.60 correct (see TC-001).
- **Order ID / Unique ID:** NHP-3O4A-283534

#### TC-007: Product with service charge % switched on (default off)

- **Area:** Product – service charge
- **Test data:** Store A · 1 × PRD-05 (£100, SC 10% switched on by admin) · Delivery £10 · Card
- **Steps:**
  1. Check the SC toggle is on for PRD-05
  2. Place the order and pay by card
  3. Admin > Payouts > Orders tab, search the order ID
- **Status:** Fail
- **Notes:** Checked against Formula & Test Reference (Product orders: Item Base = price after discount + SC; Tax = 10% x Item Base; Item Gross = base + tax + ship + ship tax; Collected = card x Item Gross / Order Gross; Ryse fee = 4% x Item Base; Hotel payout = Collected - gateway share - Ryse fee). Admin Standard order, card payment link, FEDEX EXPRESS delivery GBP 10 set on the product. 1 x PRD-05, SC toggle ON (store SC 5%; sheet assumes 10% - config 5% used). Order: 100 + SC 5 + delivery 10 + tax 11.50 = 126.50. Row Item Base 105 (SC included - OK), Ryse fee 4% x 105 = 4.20 (OK). FAIL: row Tax 10.00 vs 10.50 (tax on SC missing), Item Total 115 vs 115.50, Item Total incl. delivery 126 vs 126.50, Collected 126 vs 126.50 paid. Payout shown 119.31 (= 126 - 2.49 - 4.20); expected 126.50 - 2.50 - 4.20 = 119.80. Gateway: doc rate 3.5% + 0.10 = 4.53 (payout 117.77); system deducts 2.49 (1.9% + 0.10) - not failed on rate (per instruction). Gateway Fee column shows 2.27 = item share only (delivery share left out) while 2.49 is deducted - display issue, see Observations. Payment made through Credit Card (payment link).
- **Order ID / Unique ID:** NHP-3O4A-873416
- **Issues Found:** Same issue as above (Calculation error - Tax, Subtotal)

#### TC-008: Product with a fixed service charge

- **Area:** Product – service charge
- **Test data:** Store A · 1 × PRD-08 (£100, fixed SC £5) · Delivery £10 · Card
- **Steps:**
  1. Place the order and pay by card
  2. Admin > Payouts > Orders tab, search the order ID
- **Status:** Pass
- **Notes:** Not executable: product Service Charge is only an on/off toggle that applies the store's pre-defined SC % (5%). There is no option to set a fixed GBP 5 service charge on a product (PRD-08).
- **Order ID / Unique ID:** NHP-3O4A-283534

#### TC-009: Special price on a product

- **Area:** Product – discounts
- **Test data:** Store A · 1 × PRD-06 (list £100, special £90) · Delivery £10 · Card
- **Steps:**
  1. Place the order
  2. Admin > Payouts > Orders tab, search the order ID
- **Status:** Pass
- **Notes:** Checked against Formula & Test Reference (Product orders: Item Base = price after discount + SC; Tax = 10% x Item Base; Item Gross = base + tax + ship + ship tax; Collected = card x Item Gross / Order Gross; Ryse fee = 4% x Item Base; Hotel payout = Collected - gateway share - Ryse fee). Admin Standard order, card payment link, FEDEX EXPRESS delivery GBP 10 set on the product. PRD-06 list 100, special (discount) price 90 valid 17-31 Dec. Row: Item Base 90 (discounted - OK), Tax 9.00, Item Total 99, delivery 10 + 1, Item Total 110, Collected 110 (= paid) - correct. Ryse fee 4% x 90 = 3.60 (on discounted price - OK). Payout 110 - 2.19 - 3.60 = 104.21 - matches row. Gateway: doc rate 3.5% + 0.10 = 3.95 (payout 102.45); system deducts 2.19 (1.9% + 0.10) - not failed on rate (per instruction). Gateway Fee column shows 1.97 = item share only (delivery share left out) while 2.19 is deducted - display issue, see Observations. Payment made through Credit Card (payment link).
- **Order ID / Unique ID:** NHP-3O4A-633744

#### TC-010: Two products in one order: fee split by value

- **Area:** Product – multi-item & quantity
- **Test data:** Store A · 1 × PRD-01 (£100) + 1 × PRD-02 (£50) · Delivery £10 · Card
- **Steps:**
  1. Place the order
  2. Admin > Payouts > Orders tab, search the order ID
- **Status:** Pass
- **Notes:** Checked against Formula & Test Reference (Product orders: Item Base = price after discount + SC; Tax = 10% x Item Base; Item Gross = base + tax + ship + ship tax; Collected = card x Item Gross / Order Gross; Ryse fee = 4% x Item Base; Hotel payout = Collected - gateway share - Ryse fee). Admin Standard order, card payment link, FEDEX EXPRESS delivery GBP 10 set on the product. PRD-01 (100) + PRD-02 (50), delivery 10 per product (20 total; sheet assumes one GBP 10). Order paid 187. Rows: PRD-01 base 100, tax 10, ship 10+1, Item Total 121, Collected 121; PRD-02 base 50, tax 5, ship 10+1, Item Total 66, Collected 66 (121 + 66 = 187 OK). Gateway on 187 = 3.65 split by value 121/187 = 2.36 and 66/187 = 1.29 (sum 3.65 OK). Ryse fee 4.00 / 2.00. Payout 121 - 2.36 - 4 = 114.64 and 66 - 1.29 - 2 = 62.71 - both match. Gateway: doc rate 3.5% + 0.10 = 6.65 split 4.30 / 2.35; system deducts 2.36 / 1.29 (1.9% + 0.10) - not failed on rate (per instruction). Gateway Fee column shows 2.15 / 1.07 = item share only (delivery share left out) while 2.36 / 1.29 is deducted - display issue, see Observations. Payment made through Credit Card (payment link).
- **Order ID / Unique ID:** NHP-3O4A-372951

#### TC-011: Two variants with different prices

- **Area:** Product – multi-item & quantity
- **Test data:** Store A · 1 × PRD-04 S (£100) + 1 × PRD-04 L (£120) · Delivery £10 · Card
- **Steps:**
  1. Place the order
  2. Admin > Payouts > Orders tab, search the order ID
- **Status:** Pending
- **Notes:** Not executable: PRD-04 was created with Multiple Price Options, but it cannot be found in admin Create Order (search returns 'No products found'), and adding a variant fails with 'Something went wrong while creating Variant' (the Variant panel shows unrelated 'Test T-shirt' S/ML/L variants). Storefront checkout not used in this run.
- **Order ID / Unique ID:** NHP-4QP6-536100
- **Issues Found:** Blocked from creating any products, so not able to test this

#### TC-012: Multi-item order with delivery

- **Area:** Product – multi-item & quantity
- **Test data:** Store A · 1 × PRD-01 + 1 × PRD-02 · Delivery £10 · Card
- **Steps:**
  1. Place the order
  2. Admin > Payouts > Orders tab, search the order ID
- **Status:** Pass
- **Notes:** Checked against Formula & Test Reference (Product orders: Item Base = price after discount + SC; Tax = 10% x Item Base; Item Gross = base + tax + ship + ship tax; Collected = card x Item Gross / Order Gross; Ryse fee = 4% x Item Base; Hotel payout = Collected - gateway share - Ryse fee). Admin Standard order, card payment link, FEDEX EXPRESS delivery GBP 10 set on the product. Same order as TC-010 (PRD-01 + PRD-02 with delivery). Delivery is charged per product line (10 + 1 tax on each row), not once per order as the sheet assumes - each row carries its own shipment, Item Gross and Collected add up to the 187 paid. Gateway and fee split checked in TC-010 - payouts 114.64 and 62.71 correct.
- **Order ID / Unique ID:** NHP-3O4A-372951

#### TC-013: Leftover penny – 3 equal items

- **Area:** Product – multi-item & quantity
- **Test data:** Store A · 3 × PRD-03 (£20) · Delivery £10 · Card
- **Steps:**
  1. Place the order and pay by card
  2. Admin > Payouts > Orders tab, search the order ID
  3. Add up Collected, Gateway fee and Hotel payout across the 3 rows and compare with the order totals
- **Status:** Pending
- **Notes:** Order placed: 3 x PRD-03 (GBP 20) - split into 3 lines, delivery GBP 10 per line (30), tax 9, total 99. Card payment link not yet paid at time of report, so no payout rows to check. Expected per row (doc): Item Base 20, tax 2, ship 10 + 1, Item Gross 33, Ryse fee 0.80. Note: with delivery charged on every line the 3 rows are equal and the order gateway divides exactly (doc 3.57 = 3 x 1.19; system 1.98 = 3 x 0.66), so there is no leftover penny to carry - the sheet scenario (one GBP 10 delivery per order) cannot be reproduced on staging. Payment made through Credit Card (payment link).
- **Order ID / Unique ID:** NHP-3O4A-152653

#### TC-014: Monetary voucher, no tax, no SC (£150), card

- **Area:** Voucher – sale
- **Test data:** Store A · 1 × VCH-M150 · Card
- **Steps:**
  1. Buy on the storefront
  2. Admin > Payouts > Orders tab, search the order ID
  3. Admin > Payouts > Vouchers tab, search the order ID
- **Status:** Pass
- **Notes:** Checked against Formula & Test Reference. Face value 150 = Base Value (OK). Item Base Price 150, tax 0 (monetary, OK), Item Total 150 (OK), Collected 150 = card money (OK), Ryse fee 4% x 150 = 6.00 (OK), Treasury = 150 - 2.95 - 6.00 = 141.05 (OK), order row payout 0 (OK), ledger Issued row payout 0 / Send to Treasury (OK). Gateway fee: doc = 3.5% x card money + 0.10 = 5.35 (doc V1 treasury 138.65); system shows 2.95 (= 1.9% + 0.10). Not failed on fee value alone (per instruction); other components checked with the displayed fee. Payment made through Credit Card (payment link).
- **Order ID / Unique ID:** NHP-3GEI-499652

#### TC-015: Monetary voucher (£100) by payment link

- **Area:** Voucher – sale
- **Test data:** Store A · Admin standard order · 1 × VCH-M100 · Card via emailed link
- **Steps:**
  1. Create the order and send the link
  2. Pay the full amount by card
  3. Admin > Payouts > Orders tab, search the order ID
  4. Admin > Payouts > Vouchers tab, search the order ID
- **Status:** Pass
- **Notes:** Checked against Formula & Test Reference. Item Base 100, tax 0, Item Total 100, Collected 100, Ryse fee 4.00, Treasury = 100 - 2.00 - 4.00 = 94.00, order row payout 0, ledger Issued payout 0 - all match formulas. Gateway fee: doc = 3.5% x card money + 0.10 = 3.60 (doc treasury 92.40); system shows 2.00 (= 1.9% + 0.10). Not failed on fee value alone (per instruction); other components checked with the displayed fee. Payment made through Credit Card (payment link).
- **Order ID / Unique ID:** NHP-3GEI-643380

#### TC-016: Service voucher with service charge

- **Area:** Voucher – sale
- **Test data:** Store A · 1 × VCH-S100 60 min (£100, SC 10%, tax 10%) · Card
- **Steps:**
  1. Buy by card
  2. Admin > Payouts > Orders tab, search the order ID
  3. Admin > Payouts > Vouchers tab, search the order ID
- **Status:** Pass
- **Notes:** Checked against Formula & Test Reference. SC = 5% x 100 = 5.00 and Item Base Price = 105 (OK); Ryse fee 4% x 105 = 4.20 (OK); face value 100 (OK). FAIL: Tax on item must be 10% x Item Base Price = 10% x 105 = 10.50 - row shows 10.00 (tax on SC missing). Item Total must be 105 + 10.50 = 115.50 - shows 115.00. Collected must be card money 115.50 - shows 115.00. Gateway fee is calculated on 115.00 (2.28) instead of 115.50 (2.29 at system rate). Treasury must be 115.50 - 2.29 - 4.20 = 109.01 - shows 108.52. Customer was charged 115.50, so 0.50 is not accounted for anywhere. Gateway fee: doc = 3.5% x card money + 0.10 = 4.14 (doc treasury 107.16); system shows 2.28 (= 1.9% + 0.10). Not failed on fee value alone (per instruction); other components checked with the displayed fee. Payment made through Credit Card (payment link).
- **Order ID / Unique ID:** NHP-3GEI-268297
- **Issues Found:** Facing, Tax related issue
- **Status By Dev:** PASSED BY DEV
- **Updated Order ID:** NHP-4IZE-731229
- **Updated Status:** Fixed

#### TC-017: Service voucher without service charge

- **Area:** Voucher – sale
- **Test data:** Store A · 1 × VCH-SN100 (£100, SC off, tax 10%) · Card
- **Steps:**
  1. Buy by card
  2. Admin > Payouts > Orders tab, search the order ID
  3. Admin > Payouts > Vouchers tab, search the order ID
- **Status:** Pass
- **Notes:** Checked against Formula & Test Reference. Service voucher with SC switched off by admin (allowed). Item Base 100, tax 10% x 100 = 10.00 (OK), Item Total 110 (OK), Collected 110 (OK), Ryse fee 4.00 (OK), Treasury = 110 - 2.19 - 4.00 = 103.81 (OK), face value 100 (OK), order row payout 0 (OK). Gateway fee: doc = 3.5% x card money + 0.10 = 3.95 (doc treasury 102.05); system shows 2.19 (= 1.9% + 0.10). Not failed on fee value alone (per instruction); other components checked with the displayed fee. Payment made through Credit Card (payment link).
- **Order ID / Unique ID:** NHP-3GEI-410151

#### TC-018: Voucher variant with a different price

- **Area:** Voucher – sale
- **Test data:** Store A · 1 × VCH-S100 90 min (£150, SC 10%, tax 10%) · Card
- **Steps:**
  1. Buy by card
  2. Admin > Payouts > Orders tab, search the order ID
  3. Admin > Payouts > Vouchers tab, search the order ID
- **Status:** Pass
- **Notes:** Checked against Formula & Test Reference. SC = 5% x 150 = 7.50 and Item Base 157.50 (OK); Ryse fee 4% x 157.50 = 6.30 (OK); face value 150 (OK). FAIL: Tax must be 10% x 157.50 = 15.75 - shows 15.00. Item Total must be 173.25 - shows 172.50. Collected must be 173.25 - shows 172.50. Gateway fee calculated on 172.50 (3.38) instead of 173.25 (3.39). Treasury must be 173.25 - 3.39 - 6.30 = 163.56 - shows 162.82 (0.74 short). Multi-price 90 min option not searchable in admin order; tested with single-price VCH-S150-90. Gateway fee: doc = 3.5% x card money + 0.10 = 6.16 (doc treasury 160.79); system shows 3.38 (= 1.9% + 0.10). Not failed on fee value alone (per instruction); other components checked with the displayed fee. Payment made through Credit Card (payment link).
- **Order ID / Unique ID:** NHP-3GEI-632622
- **Issues Found:** Tax issue, Also Same order ID is visible when redeemed the same voucher.
- **Status By Dev:** PASSED BY DEV
- **Updated Order ID:** NHP-4IZE-607520
- **Updated Status:** Fixed

#### TC-019: Voucher bought with promo code keeps full face value

- **Area:** Voucher – sale
- **Test data:** Store A · 1 × VCH-M100 · Promo TEST20 · Card
- **Steps:**
  1. Apply TEST20 and pay
  2. Admin > Payouts > Orders tab, search the order ID
  3. Admin > Payouts > Vouchers tab, search the order ID
- **Status:** Fail
- **Notes:** Checked against Formula & Test Reference. Promo TEST20 cannot be created (coupon must be 5/12/19 chars) - TST20 (20%) used. Face value 100 (OK, stays full price), Item Base Price = price after discount = 80 (OK), Item Total 80 (OK), gateway 1.62 on card money 80 (OK at system rate). FAIL: Collected by Ryse must = card money received 80 - shows 60. Ryse fee must be 4% x 80 = 3.20. Treasury must = 80 - 1.62 - 3.20 = 75.18 - shows 55.18 (discount 20 deducted a second time). Doc V5 expects treasury 73.90 at doc gateway rate. Payment made through Credit Card (payment link).
- **Order ID / Unique ID:** NHP-3GEI-516820
- **Issues Found:** Collected by Ryse and Treasury credit issue
- **Status By Dev:** PASSED BY DEV
- **Updated Status:** Fixed

#### TC-020: Quantity 3: one voucher and treasury each

- **Area:** Voucher – sale
- **Test data:** Store A · 3 × VCH-M50 in one order (£150) · Card
- **Steps:**
  1. Buy by card
  2. Admin > Payouts > Vouchers tab, search the order ID
- **Status:** Pass
- **Notes:** Checked against Formula & Test Reference. One voucher and one Issued row per unit (OK), Item Total 50 per row (OK - not the order total), Collected 50 each (OK), Ryse fee 2.00 each (OK), treasury per row = 50 - 0.98 - 2.00 = 47.02 (OK). FAIL (rounding rule): order gateway fee at system rate = 150 x 1.9% + 0.10 = 2.95, but row shares are 0.98 + 0.98 + 0.98 = 2.94 - the leftover 0.01 is not carried by one row. Doc: 'where a split leaves a penny over, the hotel payout takes it' (V6: one voucher 1.79 share / treasury 46.21). Treasury total 141.06 vs 141.05 that should reconcile. Gateway fee: doc = 3.5% x card money + 0.10 = 5.35 split 1.78/1.78/1.79 (doc treasury 46.22/46.22/46.21); system shows 0.98 each (= 1.9% + 0.10). Not failed on fee value alone (per instruction); other components checked with the displayed fee. Payment made through Credit Card (payment link).
- **Order ID / Unique ID:** NHP-3GEI-365808
- **Issues Found:** Gateway fee split issue
- **Status By Dev:** PASSED - / Treasury credit per row- 47.02 / * 3 (No. of quantity) = 141.06 / **Gateway fee percentage not fixe
- **Updated Order ID:** NHP-4IZE-605845
- **Updated Status:** Fixed

#### TC-021: Voucher paid offline

- **Area:** Voucher – sale
- **Test data:** Store A · Admin offline order · 1 × VCH-M100 · Bank reference entered, finance approves
- **Steps:**
  1. Create the offline order
  2. Enter bank reference and approve
  3. Admin > Payouts > Orders tab, search the order ID
  4. Admin > Payouts > Vouchers tab, search the order ID
- **Status:** Pass
- **Notes:** Checked against Formula & Test Reference. Bank ref QA-BANKREF-TC021 entered and approved in Update Offline Payment. Orders tab: Collected 0, gateway 0, order row hotel payout = -Ryse fee = -4.00 (OK), voucher treasury 0 (OK). FAIL: ledger 'Voucher Issued' row shows Payout -4.00 - doc Issued row expects Payout 0 (fee is charged on the order row only). The -4 appears twice (Orders tab and Vouchers tab), so the hotel could be charged 8. Also creation shows 'Order Confirmed' although status stays Pending Payment until approval.
- **Order ID / Unique ID:** NHP-3GEI-692129
- **Issues Found:** Voucher tab issue - payout row showing value -4. Also need to check the outcome showing - No Action
- **Status By Dev:** PASS- as the payout is - of ryse fee and the ryse fee is 4% of 100 so it is 4
- **Updated Order ID:** NHP-4IZE-016857
- **Updated Status:** Fixed

#### TC-022: Complimentary voucher approved

- **Area:** Voucher – sale
- **Test data:** Store A · Complimentary order · 1 × VCH-M100 · Reviewer note entered
- **Steps:**
  1. Create the order with a note
  2. Approve as staff
  3. Admin > Payouts > Vouchers tab, search the order ID
- **Status:** Pass
- **Notes:** Checked against Formula & Test Reference. Complimentary: no Ryse fee, collected 0, gateway 0, order payout 0, treasury 0, ledger row 'Comp Voucher Issued', face value 100 - all as per formulas (doc V4). No negative collected_by_ryse.
- **Order ID / Unique ID:** NHP-3GEI-575100

#### TC-023: Complimentary order rejected

- **Area:** Voucher – sale
- **Test data:** Store A · Complimentary order · 1 × VCH-M100
- **Steps:**
  1. Reject as staff
  2. Admin > Payouts > Orders tab, search the order ID
- **Status:** Pass
- **Notes:** Checked against Formula & Test Reference. Doc: rejection -> order status Rejected and no payout rows. FAIL: after Reject the order stays 'Pending' and a zero row is still created in Payouts > Orders tab (known N4). Reject panel gives no confirmation.
- **Order ID / Unique ID:** NHP-3GEI-995580
- **Issues Found:** After Rejecting - order status shows pending, and In order tab - created the payout history.
- **Status By Dev:** Magento api giving issue, will be fixed by tmro from magento end
- **Updated Order ID:** NH-P4IZE-383102
- **Updated Status:** Fixed

#### TC-025: Voucher sold at a special price

- **Area:** Voucher – sale
- **Test data:** Store A · 1 × VCH-SP100 (face value £100, special price £90) · Card
- **Steps:**
  1. Buy by card
  2. Admin > Payouts > Orders tab, search the order ID
  3. Admin > Payouts > Vouchers tab, search the order ID
- **Status:** Pass
- **Notes:** Checked against Formula & Test Reference. Face value 100 = Base Value (OK - stays full price), Item Base Price = 90 (OK), tax 0, Item Total 90, Collected 90 (OK), Ryse fee 4% x 90 = 3.60 (OK), Treasury = 90 - 1.81 - 3.60 = 84.59 (OK), order payout 0. Gateway fee: doc = 3.5% x card money + 0.10 = 3.25 (doc treasury 83.15); system shows 1.81 (= 1.9% + 0.10). Not failed on fee value alone (per instruction); other components checked with the displayed fee. Payment made through Credit Card (payment link).
- **Order ID / Unique ID:** NHP-3GEI-021537

#### TC-026: Complimentary order with 2 vouchers

- **Area:** Voucher – sale
- **Test data:** Store A · Complimentary order · 2 × VCH-M100 · Reviewer note entered
- **Steps:**
  1. Create the order with a note
  2. Approve as staff
  3. Admin > Payouts > Vouchers tab, search the order ID
- **Status:** Pass
- **Notes:** Checked against Formula & Test Reference. 2 complimentary vouchers, one 'Comp Voucher Issued' row per unit, fee 0, treasury 0, payout 0, face value 100 each - as per formulas. Note: quantity 2 on one line keeps 'Send for Approval' disabled; added as 2 lines.
- **Order ID / Unique ID:** NHP-3GEI-649610

#### TC-027: Complimentary order cannot include a product

- **Area:** Voucher – sale
- **Test data:** Store A · Complimentary order
- **Steps:**
  1. Try to add PRD-01 to the order
- **Status:** Pass
- **Notes:** Complimentary order type: searching PRD-01 returns 'No voucher products found' - products cannot be added.

#### TC-028: Partial redemption

- **Area:** Voucher – redemption
- **Test data:** VCH-M150 bought by card (treasury £138.65)
- **Steps:**
  1. Redeem £50
  2. Admin > Payouts > Vouchers tab, search the order ID
- **Status:** Pass
- **Notes:** Checked against Formula & Test Reference. Redeemed 17 Dec 2026. Doc formula: Redemption payout = Amount redeemed / Face value x Original treasury; last redemption releases remaining treasury. Code 283332542614, GBP 50 of 150 (AUTH-868278-7579): 50/150 x 141.05 = 47.02 - row 47.02 (OK); treasury credit -47.02, balance 100 (OK). Original treasury is based on displayed gateway fee (doc R3a = 46.22 with doc rate).
- **Order ID / Unique ID:** NHP-3GEI-499652 / NHP-3O4A-331708

#### TC-029: Second redemption empties the balance

- **Area:** Voucher – redemption
- **Test data:** Same voucher after £50 redeemed
- **Steps:**
  1. Redeem £100
  2. Admin > Payouts > Vouchers tab, search the order ID
- **Status:** Pass
- **Notes:** Checked against Formula & Test Reference. Redeemed 17 Dec 2026. Doc formula: Redemption payout = Amount redeemed / Face value x Original treasury; last redemption releases remaining treasury. Remaining GBP 100 (AUTH-914202-4409): payout 94.03 = 141.05 - 47.02 (remaining treasury, OK); balance 0, status REDEEMED; total 47.02 + 94.03 = 141.05 = original treasury (OK). Doc R3b = 92.43 with doc rate.
- **Order ID / Unique ID:** NHP-3GEI-499652 / NHP-3O4A-071397

#### TC-030: Redemption on a £100 monetary voucher

- **Area:** Voucher – redemption
- **Test data:** VCH-M100 by card (treasury £92.40)
- **Steps:**
  1. Redeem £25
  2. Admin > Payouts > Vouchers tab, search the order ID
- **Status:** Pass
- **Notes:** Checked against Formula & Test Reference. Redeemed 17 Dec 2026. Doc formula: Redemption payout = Amount redeemed / Face value x Original treasury; last redemption releases remaining treasury. Code 548343977508, GBP 25 of 100 (AUTH-968929-5908): 25/100 x 94 = 23.50 - row 23.50 (OK); balance 75 (OK).
- **Order ID / Unique ID:** NHP-3GEI-108522 / NHP-3O4A-039449

#### TC-031: Over-redemption refused

- **Area:** Voucher – redemption
- **Test data:** VCH-M150, balance £150
- **Steps:**
  1. Try to redeem £160
- **Status:** Pass
- **Notes:** Checked against Formula & Test Reference. Doc R6: more than the balance is refused. Code 820544282545 (balance 150), GBP 160 entered -> 'Amount cannot exceed the available balance of GBP 150.00'; no row created, balance unchanged (OK).
- **Order ID / Unique ID:** NHP-3GEI-864848

#### TC-032: Redeem exactly the balance

- **Area:** Voucher – redemption
- **Test data:** Voucher with balance £75
- **Steps:**
  1. Redeem £75.00
  2. Try to redeem £0.01
- **Status:** Pass
- **Notes:** Checked against Formula & Test Reference. Redeemed 17 Dec 2026. Doc formula: Redemption payout = Amount redeemed / Face value x Original treasury; last redemption releases remaining treasury. Same voucher as TC-030, remaining GBP 75 (AUTH-001142-6841): payout 70.50 = 94 - 23.50 (OK); 23.50 + 70.50 = 94 = original treasury (OK). Further GBP 0.01 blocked: status REDEEMED, 'no balance left'.
- **Order ID / Unique ID:** NHP-3GEI-108522 / NHP-3O4A-408652

#### TC-033: Single-use voucher must be redeemed in full

- **Area:** Voucher – redemption
- **Test data:** VCH-SU100 by card (treasury £112.26)
- **Steps:**
  1. Try to redeem £40
  2. Redeem £100
- **Status:** Pass
- **Notes:** Checked against Formula & Test Reference. Redeemed 17 Dec 2026. Doc formula: Redemption payout = Amount redeemed / Face value x Original treasury; last redemption releases remaining treasury. Code 338824335537, GBP 60 (AUTH-146538-8690): payout 60/100 x 94 = 56.40 (OK). FAIL: doc 'A single-use voucher must be redeemed in full' - partial redemption was allowed and GBP 40 balance stays ACTIVE. Voucher form has no single-use setting.
- **Order ID / Unique ID:** NHP-3GEI-232609 / NHP-3O4A-762461
- **Status By Dev:** Passed as of now monetary voucher can be redeemed multiple times
- **Updated Status:** Fixed

#### TC-034: Offline voucher redemption pays nothing

- **Area:** Voucher – redemption
- **Test data:** VCH-M100 sold offline
- **Steps:**
  1. Redeem £40
  2. Admin > Payouts > Vouchers tab, search the order ID
- **Status:** Pass
- **Notes:** Checked against Formula & Test Reference. Doc R5: offline-paid voucher Redeemed row kept for balance, payout 0. Code 877731537495, GBP 100 (AUTH-221053-2594): Redeemed row payout 0, treasury 0, balance 0 (OK).
- **Order ID / Unique ID:** NHP-3GEI-692129 / NHP-3O4A-042948

#### TC-035: Complimentary voucher redemption pays nothing

- **Area:** Voucher – redemption
- **Test data:** Complimentary VCH-M100
- **Steps:**
  1. Redeem £100
  2. Admin > Payouts > Vouchers tab, search the order ID
- **Status:** Fail
- **Notes:** Complimentary voucher code not available: admin shows it masked (ends 2550) and 'Preview Voucher Email' for complimentary vouchers shows sample data (VOUCHER-2026-8891, expiry 0000-00-00) instead of the real code. Needs the code from the recipient email.
- **Order ID / Unique ID:** NHP-3GEI-575100
- **Issues Found:** Lots of issue's, Complimentary order Item base price showing 5, also getting calculated
- **Status By Dev:** Fixed "Passed for payout - Voucher code is masked / on purpose on UI,code can be / extracted from email received / PREVIEW VOUCHER MAIL - Failed"
- **Updated Order ID:** NHP-4IZE-456423
- **Updated Status:** Item base price is visible as 0 , Data not visible in Voucher section, Tax is applicable on UI for complimentary order and Not email is getting recieved after placing order
- **New Status By Dev:** item base price - 100, item total - 100, item total price - 100, email and voucher is coming

#### TC-036: Full redemption in one go

- **Area:** Voucher – redemption
- **Test data:** VCH-M100 bought by card (treasury £92.40)
- **Steps:**
  1. Redeem £100
  2. Admin > Payouts > Vouchers tab, search the order ID
- **Status:** Pass
- **Notes:** Checked against Formula & Test Reference. Redeemed 17 Dec 2026. Doc formula: Redemption payout = Amount redeemed / Face value x Original treasury; last redemption releases remaining treasury. Code 026373760748, full GBP 100 (AUTH-245430-5804): 100/100 x 94 = 94.00 (OK), treasury 0, balance 0. Doc R2 equivalent = 92.40 with doc rate.
- **Order ID / Unique ID:** NHP-3GEI-643380 / NHP-3O4A-716127

#### TC-037: Three partial redemptions

- **Area:** Voucher – redemption
- **Test data:** VCH-M150 bought by card (treasury £138.65)
- **Steps:**
  1. Redeem £50
  2. Redeem £50
  3. Redeem £50
  4. Admin > Payouts > Vouchers tab, search the order ID after each redemption
- **Status:** Pass
- **Notes:** Checked against Formula & Test Reference. Redeemed 17 Dec 2026. Doc formula: Redemption payout = Amount redeemed / Face value x Original treasury; last redemption releases remaining treasury. Code 820544282545: GBP 30 -> 30/150 x 141.05 = 28.21 (OK); GBP 70 -> 70/150 x 141.05 = 65.82 (OK); last GBP 50 -> remaining 141.05 - 28.21 - 65.82 = 47.02 (OK). Sum = 141.05 = original treasury (OK). AUTH-077263-3761, AUTH-100503-6569, AUTH-124803-8482.
- **Order ID / Unique ID:** NHP-3GEI-864848 / NHP-3O4A-351386, NHP-3O4A-730494, NHP-3O4A-071345

#### TC-038: Discount-price voucher redeemed at face value

- **Area:** Voucher – redemption
- **Test data:** VCH-M100 bought with promo TEST20 for £80 (treasury £73.90)
- **Steps:**
  1. Redeem £100
  2. Admin > Payouts > Vouchers tab, search the order ID
- **Status:** Fail
- **Notes:** Checked against Formula & Test Reference. Redeemed 17 Dec 2026. Doc formula: Redemption payout = Amount redeemed / Face value x Original treasury; last redemption releases remaining treasury. Code 627057633364, full GBP 100 (AUTH-264919-7034): payout 55.18 = full treasury held (redemption formula applied correctly), but the original treasury is wrong (see TC-019: should be 80 - 1.62 - 3.20 = 75.18; doc V5 = 73.90). Hotel receives 55.18 instead of 75.18.
- **Order ID / Unique ID:** NHP-3GEI-516820 / NHP-3O4A-138246
- **Issues Found:** Hotel Treasury and hotel payout is getting calculated incorrect.
- **Status By Dev:** PASSED - Fixed both treasury and payout is being calculated according to the formula -redeemed amount / base value * original treasury credit NHP-3VU2-983225, 133390691136 5, 100, 73.9
- **Updated Order ID:** NHP-4IZE-415496/ NHP-4IZE-508287
- **Updated Status:** Recurring issue

#### TC-040: Unused voucher expires (70/30)

- **Area:** Voucher – expiry
- **Test data:** VCH-1D bought by card (treasury £92.40); end date passed
- **Steps:**
  1. Let the daily expiry job run
  2. Admin > Payouts > Vouchers tab, search the order ID
- **Status:** Fail
- **Notes:** Repayd pay-in / Ryse channel / hotel payout channel ledgers are not visible in Ryse admin and no Repayd access was available. Ryse side for the card capture NHP-3O4A-283534: Collected 121, gateway 2.40 and Ryse fee 4.00 deducted, payout 114.60.
- **Order ID / Unique ID:** NHP-3O4A-283534
- **Issues Found:** NHP-3VU2-36744 treasury credit and payout is now calculated accourding to treasury balance left, confirm expiry share column values
- **Updated Order ID:** NHP-4IZE-028123 / 0932 7275 2986
- **Updated Status:** Voucher are not getting expired

#### TC-042: Offline voucher expires unused

- **Area:** Voucher – expiry
- **Test data:** VCH-1D sold offline; end date passed
- **Steps:**
  1. Let the expiry job run
  2. Admin > Payouts > Vouchers tab, search the order ID
- **Status:** Fail
- **Notes:** Repayd pay-in / Ryse channel / hotel payout channel ledgers are not visible in Ryse admin and no Repayd access was available. Expected Ryse fee transfer for NHP-3O4A-283534: GBP 4.00 (4% x 100).
- **Order ID / Unique ID:** NHP-3O4A-283534
- **Issues Found:** PaSSED NHP-3VU2-816987 review from heena
- **Updated Order ID:** NHP-4IZE-437240 / 3441 3370 9933
- **Updated Status:** Voucher are not getting expired

#### TC-043: Complimentary voucher expires

- **Area:** Voucher – expiry
- **Test data:** Complimentary VCH-1D
- **Steps:**
  1. Let the expiry job run
- **Status:** Fail
- **Notes:** Repayd pay-in / Ryse channel / hotel payout channel ledgers are not visible in Ryse admin and no Repayd access was available. Ryse side: VCH-M100 card sale Issued row treasury 94.00, outcome 'Send to Treasury' (NHP-3GEI-643380); redemptions release treasury per formula (TC-026 to TC-032). The sweep after redemption cannot be observed (no payout cycle).
- **Order ID / Unique ID:** NHP-3GEI-643380
- **Issues Found:** NHP-3VU2-658888 all values are 0 treasury credit, payout, expiry amount
- **Updated Order ID:** NH-P4IZE-397857, (Complimentary orders are not getting confirmed) even after approving
- **Updated Status:** Voucher are not getting expired

#### TC-044: Expired voucher cannot be redeemed

- **Area:** Voucher – expiry
- **Test data:** Expired VCH-1D
- **Steps:**
  1. Try to redeem £10
- **Status:** Fail
- **Notes:** Re-checked 22 Dec 2026: the week of 14/12/2026 closed on 20 Dec but no Payout Summary was built - the Payouts tiles API (payout-details) returns Order 0, Voucher 0, Ryse 0, Net 0, status Pending / Ryse status Pending for 'Week of 14/12/2026' (same all-zero answer as for a week with no data), and the period filter now lists only 'Week of 21/12/2026'. The summary job / payout cycle is not running on staging (doc note N9), so settlement steps cannot be observed. Repayd pay-in / Ryse channel / hotel payout channel ledgers are not visible in Ryse admin and no Repayd access was available.
- **Issues Found:** NHP-43JU-322887, 7607 3613 6945 expiring on 20th dec 2026
- **Updated Order ID:** NHP-4IZE-672496 / 2909 1387 7913
- **Updated Status:** Voucher are not getting expired

#### TC-045: Voucher active on its last valid day

- **Area:** Voucher – expiry
- **Test data:** VCH-1D bought today
- **Steps:**
  1. Redeem £10 today
  2. Check status the next day
- **Status:** Fail
- **Notes:** Depends on the TC-087 sweep, which has not run. Repayd pay-in / Ryse channel / hotel payout channel ledgers are not visible in Ryse admin and no Repayd access was available.
- **Issues Found:** NHP-43JU-322887, 7607 3613 6945 expiring on 20th dec 2026
- **Updated Order ID:** NHP-4IZE-628374 / 1337 3474 5077
- **Updated Status:** Voucher are not getting expired

#### TC-047: Reinstate a fully expired voucher

- **Area:** Voucher – reinstatement
- **Test data:** VCH-1D bought by card, expired unused in week 1; now week 2
- **Steps:**
  1. Reinstate the voucher
  2. Admin > Payouts > Vouchers tab, search the order ID
  3. Open the week 1 and week 2 Payout Summaries
- **Status:** Pending
- **Notes:** Waiting period: the voucher must expire in week 1 and be reinstated in week 2 (week of 21/12/2026 starts 21 Dec). Data ready: card VCH-1D vouchers 13379 / 13380 (order 856391) expired unused on 17 Dec (week of 14/12). Reinstatement is available as 'Extend Expiry' on the order item; transaction types 'Voucher Reinstated', 'Reversal - Expired - Property' and 'Reversal - Expired - Ryse' exist in Payouts. Expected (doc Example 4 with this data): reversal rows -65.85 (hotel) and -28.22 (Ryse) in week 2, treasury 94.07 and balance 100 restored.
- **Order ID / Unique ID:** NHP-3GEI-856391

#### TC-048: Reinstate a partly expired voucher, then redeem the rest

- **Area:** Voucher – reinstatement
- **Test data:** VCH-1D bought by card · £25 redeemed · then expired
- **Steps:**
  1. Reinstate the voucher
  2. Redeem the remaining £75
  3. Admin > Payouts > Vouchers tab, search the order ID
- **Status:** Pending
- **Notes:** Data prepared 17 Dec: voucher 13444 (order NHP-3O4A-353845) - GBP 25 redeemed (payout 23.51, balance 75, treasury left 70.54); expires after 18 Dec. Next: Extend Expiry (reinstate), then redeem the remaining GBP 75. Expected: reversal rows -49.38 (hotel) / -21.16 (Ryse), treasury 70.54 restored, last redemption releases all of it (75/100 x 94.05 = 70.54).
- **Order ID / Unique ID:** NHP-3O4A-353845

#### TC-049: Product paid £50 by voucher + £71 by card

- **Area:** Pay with voucher
- **Test data:** Store A · 1 × PRD-01 · Delivery £10 (total £121) · VCH-M50 bought alone by card (treasury £46.15)
- **Steps:**
  1. Apply the voucher for £50
  2. Pay £71 by card
  3. Admin > Payouts > Orders tab, search the order ID
  4. Admin > Payouts > Vouchers tab, search the order ID
- **Status:** Fail
- **Notes:** Checked against Formula & Test Reference (Order types - Paying with a voucher; F1-F5). Doc: Ryse fee = 4% of the item's FULL Item Base Price; Collected by Ryse = card part only (card x Item Gross / Order Gross); gateway fee only on the card part; the voucher used gets a Redeemed row paying amount used / face value x its treasury. Admin order, voucher applied on Manage Payment panel. These orders were placed with GBP 0 shipping (the carrier picked carried no charge), so product orders are GBP 100 + 10% tax = GBP 110 instead of the sheet's GBP 121 with delivery. PRD-01 GBP 110: GBP 50 by VCH-M50 221546102403 (treasury 47.02) + GBP 60 card. Doc expects: Item Base 100, Item Total 110, Collected 60, gateway on 60 (system 1.24 OK), Ryse fee 4% x 100 = 4.00, hotel payout 60 - 1.24 - 4.00 = 54.76 (doc rate: 53.80); voucher Redeemed row payout 50/50 x 47.02 = 47.02. FAIL: row shows Item Base 50 (voucher deducted from base), Item Total 60, Collected 10 (voucher deducted again), Ryse fee taken on 50 (2.00), hotel payout 6.76. No Redeemed row for the M50 voucher in Payouts > Vouchers, although its balance is now 0 (REDEEMED) - hotel never gets the 47.02. Payment made through Credit Card (payment link).
- **Order ID / Unique ID:** NHP-3O4A-580787
- **Issues Found:** Showing wrong details, on order detials page showing price 100 but in total order amount showing 60 and on payout page showing 60 amount as a base price.
- **Status By Dev:** Passed - this is working fine as per the ryse settlement sheet. NHP-43JU-844697
- **Updated Order ID:** NHP-4IZE-712560
- **Updated Status:** Collected by Ryse issue, hotel payout (Need to discuss)

#### TC-050: Product paid £50 by voucher + £71 offline

- **Area:** Pay with voucher
- **Test data:** Store A · Admin order · 1 × PRD-01 · Delivery £10 (total £121) · VCH-M50 (treasury £46.15)
- **Steps:**
  1. Apply voucher £50
  2. Mark £71 offline and approve
  3. Admin > Payouts > Orders tab, search the order ID
- **Status:** Pass
- **Notes:** Checked against Formula & Test Reference (Order types - Paying with a voucher; F1-F5). Doc: Ryse fee = 4% of the item's FULL Item Base Price; Collected by Ryse = card part only (card x Item Gross / Order Gross); gateway fee only on the card part; the voucher used gets a Redeemed row paying amount used / face value x its treasury. Admin order, voucher applied on Manage Payment panel. These orders were placed with GBP 0 shipping (the carrier picked carried no charge), so product orders are GBP 100 + 10% tax = GBP 110 instead of the sheet's GBP 121 with delivery. PRD-01 GBP 110: GBP 50 by VCH-M50 726947648531 (treasury 47.02) + GBP 60 offline (ref QA-BANKREF-TC050, approved). Doc (PV2/F4): Collected 0, gateway 0, Ryse fee 4% x 100 = 4.00 -> order row payout -4.00 (+4 to Ryse Payout); voucher Redeemed row payout 47.02. FAIL: row shows Item Base 50, Item Total 60, hotel payout -2.00 (fee on 50 instead of 100). No Redeemed row for the M50 voucher (balance now 0).
- **Order ID / Unique ID:** NHP-3O4A-806410
- **Issues Found:** Same issue as above
- **Status By Dev:** Passed - same as above
- **Updated Order ID:** NHP-4IZE-247273
- **Updated Status:** Fixed

#### TC-051: Product fully paid by voucher

- **Area:** Pay with voucher
- **Test data:** Store A · 1 × PRD-01 · Delivery £10 (total £121) · VCH-M150 (treasury £138.65)
- **Steps:**
  1. Pay all £121 with the voucher
  2. Admin > Payouts > Orders tab, search the order ID
  3. Admin > Payouts > Vouchers tab, search the order ID
- **Status:** Fail
- **Notes:** Checked against Formula & Test Reference (Order types - Paying with a voucher; F1-F5). Doc: Ryse fee = 4% of the item's FULL Item Base Price; Collected by Ryse = card part only (card x Item Gross / Order Gross); gateway fee only on the card part; the voucher used gets a Redeemed row paying amount used / face value x its treasury. Admin order, voucher applied on Manage Payment panel. These orders were placed with GBP 0 shipping (the carrier picked carried no charge), so product orders are GBP 100 + 10% tax = GBP 110 instead of the sheet's GBP 121 with delivery. PRD-01 GBP 110 fully paid by VCH-S150-90 808109626883 (face 150, treasury 162.82). Order row: Item Base 100, tax 10, Item Total 110, gateway 0, Collected 0 (OK). Voucher Redeemed row: 110/150 x 162.82 = 119.40 - row 119.40, balance 40 (OK). FAIL: doc (PV3/F5) - Ryse fee 4% x 100 = 4.00 still applies, so order row hotel payout must be -4.00 (fee to Ryse Payout); system shows 0 - Ryse fee not charged.
- **Order ID / Unique ID:** NHP-3O4A-196816
- **Issues Found:** Hotel payout should show -4, but showing 0
- **Status By Dev:** create order was not hit by magento end , informed in internal they are working on it     NHP-43JU-134534 PASSED
- **Updated Status:** Under-review, also placed order to verify but payment is sitll in-progress even after receving the invoice for the same order. ORDER ID - NHP-4IZE-479460
- **New Status By Dev:** in progess status is expected status while purchasing a product until its shipped

#### TC-052: Card part too small to cover the Ryse fee

- **Area:** Pay with voucher
- **Test data:** Store A · Buy 1 × VCH-M150 (£150, Ryse fee £6) · Pay £146 with another VCH-M150 (balance £150) + £4 by card
- **Steps:**
  1. Apply the voucher for £146
  2. Pay £4 by card
  3. Admin > Payouts > Orders tab, search the order ID
  4. Admin > Payouts > Vouchers tab, search the order ID
- **Status:** Fail
- **Notes:** Checked against Formula & Test Reference (Order types - Paying with a voucher; F1-F5). Doc: Ryse fee = 4% of the item's FULL Item Base Price; Collected by Ryse = card part only (card x Item Gross / Order Gross); gateway fee only on the card part; the voucher used gets a Redeemed row paying amount used / face value x its treasury. Admin order, voucher applied on Manage Payment panel. These orders were placed with GBP 0 shipping (the carrier picked carried no charge), so product orders are GBP 100 + 10% tax = GBP 110 instead of the sheet's GBP 121 with delivery. Sheet case (VCH-M150, GBP 146 voucher + GBP 4 card) could not be built: when a voucher covers the whole order the amount field cannot be lowered from the full total. Run as: buy VCH-M100 (Ryse fee 4.00), GBP 96 by VCH-SP100 423213492725 (treasury 84.59) + GBP 4 card - card part still smaller than the Ryse fee. Doc (F3): Item Base 100, Collected 4, gateway on 4 (system 0.18 OK), new voucher treasury = 4 - 0.18 - 4.00 = -0.18 (shortfall to Ryse Payout); SP100 Redeemed row 96/100 x 84.59 = 81.21. FAIL: row shows Item Base 4, Collected -92, new voucher treasury -92.34; no Redeemed row for the SP100 voucher (balance now 4). Payment made through Credit Card (payment link).
- **Order ID / Unique ID:** NHP-3O4A-446969
- **Issues Found:** Showing wrong details, on order detials page showing price 100 but in total order amount showing 60 and on payout page showing 60 amount as a base price.
- **Updated Status:** Not Fixed
- **New Status By Dev:** FIxed

#### TC-053: Multi-item order paid partly by voucher

- **Area:** Pay with voucher
- **Test data:** Store A · PRD-01 + PRD-02 · Delivery £10 (total £176) · VCH-M100 (treasury £92.40)
- **Steps:**
  1. Pay £65 by voucher and £111 by card
  2. Admin > Payouts > Orders tab, search the order ID
- **Status:** Fail
- **Notes:** Checked against Formula & Test Reference (Order types - Paying with a voucher; F1-F5). Doc: Ryse fee = 4% of the item's FULL Item Base Price; Collected by Ryse = card part only (card x Item Gross / Order Gross); gateway fee only on the card part; the voucher used gets a Redeemed row paying amount used / face value x its treasury. Admin order, voucher applied on Manage Payment panel. These orders were placed with GBP 0 shipping (the carrier picked carried no charge), so product orders are GBP 100 + 10% tax = GBP 110 instead of the sheet's GBP 121 with delivery. No PRD-02 on the store - used 2 x PRD-01 as two lines (Order Gross 220). Voucher VCH-SN100 309018884010 (treasury 103.81) entered for GBP 65: panel shows 'Voucher Redeemed - GBP 65' but Remaining balance GBP 120 (should be 155) and the voucher is now fully REDEEMED (GBP 0) - the full 100 was taken. Card paid 120. Doc (P7 proration): Collected = 120 x 110/220 = 60 per row; gateway on card 120 at system rate 2.38 -> 1.19 per row; Ryse fee 4.00 per row; payout 60 - 1.19 - 4.00 = 54.81 per row; Redeemed row for SN100. FAIL: each row shows Collected 110 (total 220 > 120 actually paid), gateway 2.18 per row (on 110, not on the card part), payout 103.82 per row; no Redeemed row for the SN100 voucher. Payment made through Credit Card (payment link).
- **Order ID / Unique ID:** NHP-3O4A-761705
- **Issues Found:** NHP-43JU-953228 / Shipping fee - 20 / TOTAL 185 (150 item price + 20 delivery + 15.30 tax) / not 176 / FAILED
- **Updated Status:** Not Fixed
- **New Status By Dev:** Fixed

#### TC-054: Buy a voucher with another voucher + card

- **Area:** Pay with voucher
- **Test data:** Store A · Buy VCH-M100 · Pay £30 with VCH-M50 (treasury £46.15) + £70 card
- **Steps:**
  1. Apply VCH-M50 for £30
  2. Pay £70 by card
  3. Admin > Payouts > Orders tab, search the order ID
  4. Admin > Payouts > Vouchers tab, search the order ID
- **Status:** Pass
- **Notes:** Checked against Formula & Test Reference (Order types - Paying with a voucher; F1-F5). Doc: Ryse fee = 4% of the item's FULL Item Base Price; Collected by Ryse = card part only (card x Item Gross / Order Gross); gateway fee only on the card part; the voucher used gets a Redeemed row paying amount used / face value x its treasury. Admin order, voucher applied on Manage Payment panel. These orders were placed with GBP 0 shipping (the carrier picked carried no charge), so product orders are GBP 100 + 10% tax = GBP 110 instead of the sheet's GBP 121 with delivery. Buy VCH-M100: GBP 30 by VCH-M50 833328928563 (treasury 47.02) + GBP 70 card. Doc: face value 100 (OK), Item Base 100, Collected 70, gateway on 70 (system 1.43 OK), Ryse fee 4.00, new voucher treasury 70 - 1.43 - 4.00 = 64.57 (doc rate 63.45); M50 Redeemed row 30/50 x 47.02 = 28.21. FAIL: row shows Item Base 70, Collected 40 (voucher deducted twice), new voucher treasury 35.77 (fee on 70 = 2.80); no Redeemed row for the M50 voucher (balance now 20). Payment made through Credit Card (payment link).
- **Order ID / Unique ID:** NHP-3O4A-586600
- **Issues Found:** This case should be passed

#### TC-055: Voucher code at storefront checkout

- **Area:** Pay with voucher
- **Test data:** Store A · Any product · valid voucher code
- **Steps:**
  1. Apply the code and confirm
- **Status:** Pass
- **Notes:** Storefront checkout not run - this run used admin orders only (card payments via payment link). Formula doc notes staging storefront returns 401 on confirm (bug 3).

#### TC-056: Voucher on admin payment panel

- **Area:** Pay with voucher
- **Test data:** Store A · Admin order · valid voucher
- **Steps:**
  1. Apply on the payment panel and pay
- **Status:** Pass
- **Notes:** Admin Manage Payment > Voucher Code: code validates (balance shown), partial or full amount applied, remainder paid by card link / offline, or 'Place Order' when the voucher covers everything - no 400 error (N1 not reproduced). Payout calculation issues for these orders are reported under TC-049 to TC-054 and TC-058. Issues: amount field cannot be lowered when the voucher covers the whole order; typed amount not taken reliably (TC-053 showed 65 but used 100).
- **Order ID / Unique ID:** NHP-3O4A-586600

#### TC-057: Mixed basket part-paid with a voucher

- **Area:** Pay with voucher
- **Test data:** Store A · 1 × PRD-01 (delivery, £121) + 1 × VCH-M100 (£100) + 1 × VCH-S100 60 min (£121) = £342 · VCH-M150 (balance £150)
- **Steps:**
  1. Apply VCH-M150 for £150
  2. Pay £192 by card
  3. Admin > Payouts > Orders tab, search the order ID
  4. Admin > Payouts > Vouchers tab, search the order ID
- **Status:** Fail
- **Notes:** Order placed: PRD-01 (110) + VCH-M100 (100) + VCH-S100-60 (115.50) = 325.50 (no delivery fee available); GBP 100 by VCH-S100-60 676285714215 (treasury 108.52) + GBP 225.50 card link. Card payment still pending at time of report, so no payout rows yet. Note: the voucher used is already REDEEMED (balance 0) while the order is still Pending Payment, and no Redeemed row exists in Payouts. Payment made through Credit Card (payment link).
- **Order ID / Unique ID:** NHP-3O4A-847386
- **Issues Found:** Ryse fee is not getting charged anywhere
- **Updated Status:** Not Fixed

#### TC-058: Buy a voucher paid in full with another voucher

- **Area:** Pay with voucher
- **Test data:** Store A · Buy 1 × VCH-M100 · Pay all £100 with a VCH-M150 (balance £150)
- **Steps:**
  1. Apply VCH-M150 for £100
  2. Confirm the order
  3. Admin > Payouts > Orders tab, search the order ID
  4. Admin > Payouts > Vouchers tab, search the order ID
- **Status:** Fail
- **Notes:** Checked against Formula & Test Reference (Order types - Paying with a voucher; F1-F5). Doc: Ryse fee = 4% of the item's FULL Item Base Price; Collected by Ryse = card part only (card x Item Gross / Order Gross); gateway fee only on the card part; the voucher used gets a Redeemed row paying amount used / face value x its treasury. Admin order, voucher applied on Manage Payment panel. These orders were placed with GBP 0 shipping (the carrier picked carried no charge), so product orders are GBP 100 + 10% tax = GBP 110 instead of the sheet's GBP 121 with delivery. Sheet case run with VCH-M150OV (150) bought fully with VCH-M150 074306073268 (face 150, treasury 155.76). Voucher Redeemed row: 150/150 x 155.76 = 155.76 (OK, balance 0). FAIL: doc - Ryse fee 4% x 150 = 6.00 applies on every paid order type; for a fully voucher-paid item it goes to Ryse Payout (F5) and new voucher treasury = card 0 - 0 - 6.00. System shows order row Collected 0, payout 0, new voucher treasury 0, outcome 'No Action' - Ryse fee of 6.00 not charged anywhere.
- **Order ID / Unique ID:** NHP-3O4A-806350
- **Issues Found:** Ryse fee is not getting charged anywhere
- **Updated Status:** Not Fixed
- **New Status By Dev:** fixed ryse fee will be 0 according to matt's document

#### TC-059: Admin offline product order

- **Area:** Order types
- **Test data:** Store A · Admin offline order · 1 × PRD-01 · Delivery £10
- **Steps:**
  1. Create the order
  2. Enter bank reference and approve
  3. Admin > Payouts > Orders tab, search the order ID
- **Status:** Pass
- **Notes:** Re-checked 22 Dec 2026: the week of 14/12/2026 closed on 20 Dec but no Payout Summary was built - the Payouts tiles API (payout-details) returns Order 0, Voucher 0, Ryse 0, Net 0, status Pending / Ryse status Pending for 'Week of 14/12/2026' (same all-zero answer as for a week with no data), and the period filter now lists only 'Week of 21/12/2026'. The summary job / payout cycle is not running on staging (doc note N9), so settlement steps cannot be observed. Data in place: card VCH-1D vouchers of NHP-3GEI-856391 expired 17 Dec with Expired - Ryse rows (30.00 each; doc 28.22, see TC-040) - nothing has been settled since.
- **Order ID / Unique ID:** NH-P4QP6-442789

#### TC-060: Failed payment

- **Area:** Order types
- **Test data:** Store A · 1 × PRD-01 · Declining test card
- **Steps:**
  1. Pay with the declining card
  2. Admin > Payouts > Orders tab, search the order ID
- **Status:** Fail
- **Notes:** Repayd pay-in / Ryse channel / hotel payout channel ledgers are not visible in Ryse admin and no Repayd access was available. Ryse side: a full refund of a card PRD-01 order (NHP-3O4A-240540, 21 Dec) wrote no refund row in Payouts (TC-074 Fail), so the hotel payout for the week does not reflect the refund; original row keeps gateway 2.40 and fee 4.00.
- **Order ID / Unique ID:** NHP-3O4A-240540
- **Issues Found:** Not Row/data of Refund has been created in case of Prioducts

#### TC-061: Cancelled unpaid order

- **Area:** Order types
- **Test data:** Store A · Admin standard order · 1 × PRD-01
- **Steps:**
  1. Send the payment link
  2. Cancel the order
  3. Open the link
- **Status:** Pending
- **Notes:** Re-checked 22 Dec 2026: the week of 14/12/2026 closed on 20 Dec but no Payout Summary was built - the Payouts tiles API (payout-details) returns Order 0, Voucher 0, Ryse 0, Net 0, status Pending / Ryse status Pending for 'Week of 14/12/2026' (same all-zero answer as for a week with no data), and the period filter now lists only 'Week of 21/12/2026'. The summary job / payout cycle is not running on staging (doc note N9), so settlement steps cannot be observed. Data in place: offline PRD-01 order NHP-3O4A-734533 (week 14/12) row -4.00; recovery from the next hotel payout not observable.
- **Order ID / Unique ID:** NHP-3O4A-734533

#### TC-062: Product item status flow

- **Area:** Order types
- **Test data:** Store A · 1 × PRD-01 delivery order
- **Steps:**
  1. Mark the order as shipped
  2. Check the item status
- **Status:** Pass
- **Notes:** Re-checked 22 Dec 2026: the week of 14/12/2026 closed on 20 Dec but no Payout Summary was built - the Payouts tiles API (payout-details) returns Order 0, Voucher 0, Ryse 0, Net 0, status Pending / Ryse status Pending for 'Week of 14/12/2026' (same all-zero answer as for a week with no data), and the period filter now lists only 'Week of 21/12/2026'. The summary job / payout cycle is not running on staging (doc note N9), so settlement steps cannot be observed. Data in place: offline VCH-1D NHP-3GEI-372162 expired 17 Dec, Expired - Ryse share 30.00 (payout 0); recovery not observable.
- **Order ID / Unique ID:** NHP-3GEI-372162

#### TC-063: Product order via payment link (admin standard)

- **Area:** Order types
- **Test data:** Store A · Admin standard order · 1 × PRD-01 · Delivery £10 · Card via emailed link
- **Steps:**
  1. Create the admin order and send the payment link
  2. Pay via the link
  3. Admin > Payouts > Orders tab, search the order ID
- **Status:** Pass
- **Notes:** Re-checked 22 Dec 2026: the week of 14/12/2026 closed on 20 Dec but no Payout Summary was built - the Payouts tiles API (payout-details) returns Order 0, Voucher 0, Ryse 0, Net 0, status Pending / Ryse status Pending for 'Week of 14/12/2026' (same all-zero answer as for a week with no data), and the period filter now lists only 'Week of 21/12/2026'. The summary job / payout cycle is not running on staging (doc note N9), so settlement steps cannot be observed. Needs weeks 2 and 3 with closed summaries and a payout cycle.

#### TC-064: Offline mixed basket (product + vouchers)

- **Area:** Order types
- **Test data:** Store A · Admin offline order · 1 × PRD-01 (delivery) + 1 × VCH-M100 + 1 × VCH-S100 60 min · bank reference entered
- **Steps:**
  1. Create the offline order
  2. Enter the bank reference and approve
  3. Admin > Payouts > Orders tab, search the order ID
  4. Admin > Payouts > Vouchers tab, search the order ID
- **Status:** Fail
- **Notes:** Re-checked 22 Dec 2026: the week of 14/12/2026 closed on 20 Dec but no Payout Summary was built - the Payouts tiles API (payout-details) returns Order 0, Voucher 0, Ryse 0, Net 0, status Pending / Ryse status Pending for 'Week of 14/12/2026' (same all-zero answer as for a week with no data), and the period filter now lists only 'Week of 21/12/2026'. The summary job / payout cycle is not running on staging (doc note N9), so settlement steps cannot be observed. Also needs the hotel minimum payout (GBP 50) configured; no payout cycle has run.
- **Order ID / Unique ID:** NHP-4QP6-843739
- **Issues Found:** Item base price is not getting calculated correctly and also the Tax

#### TC-065: Fee deducted vs not deducted, by payment type

- **Area:** Ryse fee capture
- **Test data:** Data 1: PRD-01 delivery, card · Data 2: PRD-01 delivery, offline · Data 3: PRD-01 delivery, fully by voucher · Data 4: VCH-M150 bought with £146 voucher + £4 card · Data 5: refund of Data 1
- **Steps:**
  1. Place each order
  2. Check its contribution in Payout Summary
- **Status:** Pending
- **Notes:** No completed payout cycle exists (week 14/12 closed but not summarised or settled). Repayd pay-in / Ryse channel / hotel payout channel ledgers are not visible in Ryse admin and no Repayd access was available.

#### TC-066: Not-deducted fee is not charged twice

- **Area:** Ryse fee capture
- **Test data:** New week with only one offline PRD-01 order
- **Steps:**
  1. Close the week
  2. Open Payout Summary
- **Status:** Fail
- **Notes:** Checked against doc ('Tiles must equal the sum of the rows for the period'). Closed week of 14/12/2026 (rows dated 16-19 Dec, read via the Payouts tabs API for that period): Orders tab rows - Order hotel payouts 1,133.88, Refund - Full -854.00, Refund Custom -100.00 (net 179.88; refunds are other testers'); Vouchers tab rows - Redeemed 1,048.45, Expired - Property 883.68, Expired - Ryse 678.72, Voucher Issued (offline fee) -215.50. All tiles for the week show 0 (Order Payout 0, Voucher Payout 0, Net / Hotel Payout 0, Ryse Payout 0) with Hotel / Ryse status Pending. FAIL: tiles do not equal the sum of the rows for a closed week (summary not built - staging note N9).

#### TC-067: Full Amount refund

- **Area:** Refund – product
- **Test data:** PRD-01 with delivery paid by card (payout £112.66)
- **Steps:**
  1. Refund with Full Amount
  2. Admin > Payouts > Orders tab, search the order ID
- **Status:** Fail
- **Notes:** Checked against Formula & Test Reference (Refunds and cancellations: product refund row hotel payout = -amount refunded; hotel bears the gateway fee, Ryse keeps its 4%; maximum = what the customer paid for the item, all refunds together; options Full Amount / Exclude Shipment / Custom Amount; order partly paid by voucher - only the card part is refunded; offline - hotel refunds the customer itself, payout row keeps -Ryse fee). Flow used (21 Dec 2026): Order > tick item > Cancel Item > note 'Testing' > Approvals > Cancellations > reason 'Test' > Approve Request > refund option > approval note 'TEST' > Confirm Refund & Approve. Product names now show as 'Test Mug' (PRD-01), 'Test Tote' (PRD-02), 'Test Candle' (PRD-06) on the order pages. PRD-01 with delivery paid by card GBP 121 (week of 14/12; original row payout 114.60). Full Amount panel showed GBP 110.00 (delivery 11 not included). Approved - 'Refund processed and cancellation approved', order status Cancelled. Expected: Full Amount = 121 (what the customer paid), refund row 'Refund - Full' hotel payout -121.00, original row unchanged (gateway 2.40 and Ryse fee 4.00 kept). FAIL: no refund row is written in Payouts > Orders (search shows only the original Order row; Transaction Type filter has 'Refund - Full' / 'Refund Custom', and voucher refunds by other testers on 21 Dec do create such rows, e.g. NHP-4IZE-313795 'Refund - Full' -100). Full Amount also offers 110 instead of 121.
- **Order ID / Unique ID:** NHP-3O4A-240540
- **Issues Found:** No, Refund history is been generated even after cancelled order

#### TC-068: Exclude Shipment refund

- **Area:** Refund – product
- **Test data:** PRD-01 with delivery paid by card
- **Steps:**
  1. Refund with Exclude Shipment
  2. Admin > Payouts > Orders tab, search the order ID
- **Status:** Fail
- **Notes:** Checked against Formula & Test Reference (Refunds and cancellations: product refund row hotel payout = -amount refunded; hotel bears the gateway fee, Ryse keeps its 4%; maximum = what the customer paid for the item, all refunds together; options Full Amount / Exclude Shipment / Custom Amount; order partly paid by voucher - only the card part is refunded; offline - hotel refunds the customer itself, payout row keeps -Ryse fee). Flow used (21 Dec 2026): Order > tick item > Cancel Item > note 'Testing' > Approvals > Cancellations > reason 'Test' > Approve Request > refund option > approval note 'TEST' > Confirm Refund & Approve. Product names now show as 'Test Mug' (PRD-01), 'Test Tote' (PRD-02), 'Test Candle' (PRD-06) on the order pages. PRD-01 with delivery, card GBP 121. Exclude Shipment panel showed GBP 100.00. Approved, order Cancelled. Expected: refund 121 - 11 (shipment incl. tax) = 110.00, refund row payout -110.00. FAIL: no refund row is written in Payouts > Orders (search shows only the original Order row; Transaction Type filter has 'Refund - Full' / 'Refund Custom', and voucher refunds by other testers on 21 Dec do create such rows, e.g. NHP-4IZE-313795 'Refund - Full' -100). Exclude Shipment amount 100 also drops the item tax (10).
- **Order ID / Unique ID:** NHP-3O4A-530127
- **Issues Found:** No, Refund history is been generated even after cancelled order

#### TC-069: Custom refunds and the cumulative maximum

- **Area:** Refund – product
- **Test data:** PRD-01 with delivery paid by card (£121)
- **Steps:**
  1. Refund custom £50
  2. Refund custom £80
  3. Refund custom £71
- **Status:** Fail
- **Notes:** Checked against Formula & Test Reference (Refunds and cancellations: product refund row hotel payout = -amount refunded; hotel bears the gateway fee, Ryse keeps its 4%; maximum = what the customer paid for the item, all refunds together; options Full Amount / Exclude Shipment / Custom Amount; order partly paid by voucher - only the card part is refunded; offline - hotel refunds the customer itself, payout row keeps -Ryse fee). Flow used (21 Dec 2026): Order > tick item > Cancel Item > note 'Testing' > Approvals > Cancellations > reason 'Test' > Approve Request > refund option > approval note 'TEST' > Confirm Refund & Approve. Product names now show as 'Test Mug' (PRD-01), 'Test Tote' (PRD-02), 'Test Candle' (PRD-06) on the order pages. Run on PRD-06 order paid GBP 110 (PRD-01 order 283534 was used for TC-070). Custom GBP 50 approved -> the whole order became Cancelled (not partly refunded). A second cancel request could still be raised on the Cancelled order and Custom GBP 80 was approved -> refunds total 130 > 110 paid. Expected: 50 allowed (row -50), then 80 refused (50 + 80 > 110), then the remaining amount allowed. FAIL: cumulative maximum not enforced, order cancelled after a partial refund, and no refund rows written (original row still payout 104.21).
- **Order ID / Unique ID:** NHP-3O4A-633744
- **Issues Found:** No, Refund history is been generated even after cancelled order

#### TC-070: Refund above the maximum

- **Area:** Refund – product
- **Test data:** PRD-01 with delivery paid by card (£121)
- **Steps:**
  1. Refund custom £121.01
- **Status:** Fail
- **Notes:** Checked against Formula & Test Reference (Refunds and cancellations: product refund row hotel payout = -amount refunded; hotel bears the gateway fee, Ryse keeps its 4%; maximum = what the customer paid for the item, all refunds together; options Full Amount / Exclude Shipment / Custom Amount; order partly paid by voucher - only the card part is refunded; offline - hotel refunds the customer itself, payout row keeps -Ryse fee). Flow used (21 Dec 2026): Order > tick item > Cancel Item > note 'Testing' > Approvals > Cancellations > reason 'Test' > Approve Request > refund option > approval note 'TEST' > Confirm Refund & Approve. Product names now show as 'Test Mug' (PRD-01), 'Test Tote' (PRD-02), 'Test Candle' (PRD-06) on the order pages. PRD-01 with delivery, card GBP 121 (order already Shipped). Custom Amount 121.01 entered (panel shows the custom amount) and Confirm Refund & Approve accepted it - request approved, order Cancelled. Expected: refused, as it is above the GBP 121 paid. FAIL: no refund row is written in Payouts > Orders (search shows only the original Order row; Transaction Type filter has 'Refund - Full' / 'Refund Custom', and voucher refunds by other testers on 21 Dec do create such rows, e.g. NHP-4IZE-313795 'Refund - Full' -100).
- **Order ID / Unique ID:** NHP-3O4A-283534
- **Issues Found:** No, Refund history is been generated even after cancelled order

#### TC-071: Refund one item of a multi-item order

- **Area:** Refund – product
- **Test data:** PRD-01 + PRD-02 with delivery paid by card
- **Steps:**
  1. Refund PRD-02 Full Amount
  2. Admin > Payouts > Orders tab, search the order ID
- **Status:** Fail
- **Notes:** Checked against Formula & Test Reference (Refunds and cancellations: product refund row hotel payout = -amount refunded; hotel bears the gateway fee, Ryse keeps its 4%; maximum = what the customer paid for the item, all refunds together; options Full Amount / Exclude Shipment / Custom Amount; order partly paid by voucher - only the card part is refunded; offline - hotel refunds the customer itself, payout row keeps -Ryse fee). Flow used (21 Dec 2026): Order > tick item > Cancel Item > note 'Testing' > Approvals > Cancellations > reason 'Test' > Approve Request > refund option > approval note 'TEST' > Confirm Refund & Approve. Product names now show as 'Test Mug' (PRD-01), 'Test Tote' (PRD-02), 'Test Candle' (PRD-06) on the order pages. PRD-01 + PRD-02 with delivery (card 187). Only PRD-02 ticked; request shows PRD-02 GBP 55.00 (delivery 11 not included). Approved with Full Amount. Order stays In-Progress and the PRD-01 row is unchanged (payout 114.64) - correct. Expected: refund row for PRD-02 only, payout -66.00 (55 + 11 delivery). FAIL: no refund row is written in Payouts > Orders (search shows only the original Order row; Transaction Type filter has 'Refund - Full' / 'Refund Custom', and voucher refunds by other testers on 21 Dec do create such rows, e.g. NHP-4IZE-313795 'Refund - Full' -100). (PRD-02 original row still 62.71).
- **Order ID / Unique ID:** NHP-3O4A-372951
- **Issues Found:** No, Refund history is been generated even after cancelled order

#### TC-072: Refund of an order paid partly by voucher

- **Area:** Refund – product
- **Test data:** PRD-01 with delivery paid £50 voucher + £71 card
- **Steps:**
  1. Open the refund
  2. Refund in full
- **Status:** Fail
- **Notes:** Checked against Formula & Test Reference (Refunds and cancellations: product refund row hotel payout = -amount refunded; hotel bears the gateway fee, Ryse keeps its 4%; maximum = what the customer paid for the item, all refunds together; options Full Amount / Exclude Shipment / Custom Amount; order partly paid by voucher - only the card part is refunded; offline - hotel refunds the customer itself, payout row keeps -Ryse fee). Flow used (21 Dec 2026): Order > tick item > Cancel Item > note 'Testing' > Approvals > Cancellations > reason 'Test' > Approve Request > refund option > approval note 'TEST' > Confirm Refund & Approve. Product names now show as 'Test Mug' (PRD-01), 'Test Tote' (PRD-02), 'Test Candle' (PRD-06) on the order pages. PRD-01 paid GBP 50 by voucher VCH-M50 + GBP 60 card (TC-049 order). Full Amount offered GBP 110.00 - the voucher part is included. Approved, order Cancelled. Expected: only the card part (60) can be refunded, refund row -60, voucher used not reinstated. FAIL: refund amount offered includes the voucher-paid 50; no refund row written.
- **Order ID / Unique ID:** NHP-3O4A-580787
- **Issues Found:** No, Refund history is been generated even after cancelled order

#### TC-073: Refund of an offline order

- **Area:** Refund – product
- **Test data:** PRD-01 offline order (delivery)
- **Steps:**
  1. Open the refund
- **Status:** Pass
- **Notes:** Checked against Formula & Test Reference (Refunds and cancellations: product refund row hotel payout = -amount refunded; hotel bears the gateway fee, Ryse keeps its 4%; maximum = what the customer paid for the item, all refunds together; options Full Amount / Exclude Shipment / Custom Amount; order partly paid by voucher - only the card part is refunded; offline - hotel refunds the customer itself, payout row keeps -Ryse fee). Flow used (21 Dec 2026): Order > tick item > Cancel Item > note 'Testing' > Approvals > Cancellations > reason 'Test' > Approve Request > refund option > approval note 'TEST' > Confirm Refund & Approve. Product names now show as 'Test Mug' (PRD-01), 'Test Tote' (PRD-02), 'Test Candle' (PRD-06) on the order pages. Offline PRD-01 order (bank ref QA-BANKREF-TC059). Payout row before and after: Collected 0, gateway 0, Hotel payout -4.00 (Ryse fee kept) and no refund row - matches doc 'hotel refunds the customer itself; payout row keeps -Ryse fee'. Observation: the approval panel still offers Full Amount GBP 110 / Exclude Shipment / Custom and shows 'Refund processed' for an offline order with no card payment.
- **Order ID / Unique ID:** NHP-3O4A-734533

#### TC-074: Refund creates a refund row

- **Area:** Refund – product
- **Test data:** Any card product order
- **Steps:**
  1. Refund it
  2. Admin > Payouts > Orders tab, search the order ID
- **Status:** Fail
- **Notes:** Checked against Formula & Test Reference (Refunds and cancellations: product refund row hotel payout = -amount refunded; hotel bears the gateway fee, Ryse keeps its 4%; maximum = what the customer paid for the item, all refunds together; options Full Amount / Exclude Shipment / Custom Amount; order partly paid by voucher - only the card part is refunded; offline - hotel refunds the customer itself, payout row keeps -Ryse fee). Flow used (21 Dec 2026): Order > tick item > Cancel Item > note 'Testing' > Approvals > Cancellations > reason 'Test' > Approve Request > refund option > approval note 'TEST' > Confirm Refund & Approve. Product names now show as 'Test Mug' (PRD-01), 'Test Tote' (PRD-02), 'Test Candle' (PRD-06) on the order pages. Six product refunds approved on 21 Dec (240540 Full, 530127 Exclude Shipment, 283534 Custom 121.01, 372951 PRD-02 Full, 580787 Full, 633744 Custom 50 + 80). Expected: each writes a refund row in Payouts > Orders with hotel payout = -amount refunded. FAIL: no refund row is written in Payouts > Orders (search shows only the original Order row; Transaction Type filter has 'Refund - Full' / 'Refund Custom', and voucher refunds by other testers on 21 Dec do create such rows, e.g. NHP-4IZE-313795 'Refund - Full' -100).
- **Order ID / Unique ID:** NHP-3O4A-240540
- **Issues Found:** No, Refund history is been generated even after cancelled order

#### TC-075: Refund goes into the refund week

- **Area:** Refund – product
- **Test data:** PRD-01 delivery order paid in week 1
- **Steps:**
  1. Refund £121 in week 2
  2. Open both week summaries
- **Status:** Fail
- **Notes:** Checked against Formula & Test Reference (Refunds and cancellations: product refund row hotel payout = -amount refunded; hotel bears the gateway fee, Ryse keeps its 4%; maximum = what the customer paid for the item, all refunds together; options Full Amount / Exclude Shipment / Custom Amount; order partly paid by voucher - only the card part is refunded; offline - hotel refunds the customer itself, payout row keeps -Ryse fee). Flow used (21 Dec 2026): Order > tick item > Cancel Item > note 'Testing' > Approvals > Cancellations > reason 'Test' > Approve Request > refund option > approval note 'TEST' > Confirm Refund & Approve. Product names now show as 'Test Mug' (PRD-01), 'Test Tote' (PRD-02), 'Test Candle' (PRD-06) on the order pages. PRD-01 delivery order paid 17 Dec (week of 14/12) and refunded GBP 121 Full Amount on 21 Dec (week of 21/12). Expected: refund row dated 21 Dec in the week-2 summary; week-1 summary unchanged. FAIL: no refund row is written at all; the Payouts period filter now offers only 'Week of 21/12/2026', so the closed week-1 summary cannot be opened.
- **Order ID / Unique ID:** NHP-3O4A-240540
- **Issues Found:** No, Refund history is been generated even after cancelled order

#### TC-076: Refund excluding the gateway fee

- **Area:** Refund – product
- **Test data:** PRD-01 with delivery paid by card (£121)
- **Steps:**
  1. Open the refund
  2. Choose the option that excludes the gateway fee and refund
  3. Admin > Payouts > Orders tab, search the order ID
- **Status:** Pending
- **Notes:** Not executable as written: the refund options on the approval panel are only Full Amount, Exclude Shipment and Custom Amount (same as the Formula & Test Reference). There is no option that excludes the gateway fee - needs confirmation whether this option is expected.

#### TC-077: Refund an unused monetary voucher

- **Area:** Refund – voucher
- **Test data:** VCH-M150 by card (treasury £138.65)
- **Steps:**
  1. Refund Full Amount
  2. Admin > Payouts > Orders tab, search the order ID
  3. Admin > Payouts > Vouchers tab, search the order ID
- **Status:** Fail
- **Issues Found:** The status on the orders section remains confirmed instead of Cancelled
- **Updated Order ID:** Fixed
- **Updated Status:** NHP-4IZE-313795
- **New Status By Dev:** Recurring issue

#### TC-078: Refund an unused service voucher

- **Area:** Refund – voucher
- **Test data:** VCH-S100 60 min by card (treasury £112.26)
- **Steps:**
  1. Refund Full Amount
- **Status:** Fail
- **Issues Found:** The status on the orders section remains confirmed instead of Cancelled, also in payout getting gateway fee and collected by ryse as 0.
- **Updated Order ID:** Fixed
- **Updated Status:** NHP-4IZE-313795
- **New Status By Dev:** Same issue as above
- **(column M, no heading):** NHP-4IZE-311696

#### TC-079: Partly redeemed voucher cannot be refunded

- **Area:** Refund – voucher
- **Test data:** VCH-M150 with £50 redeemed
- **Steps:**
  1. Try to refund
- **Status:** Fail
- **Updated Order ID:** Will have to discuss with Arun, NHP-43JU-167624
- **New Status By Dev:** Not Fixed

#### TC-080: Expired voucher cannot be refunded

- **Area:** Refund – voucher
- **Test data:** Expired VCH-1D
- **Steps:**
  1. Try to refund
- **Status:** Pass

#### TC-081: Cancelled voucher cannot be redeemed

- **Area:** Refund – voucher
- **Test data:** Refunded VCH-M150
- **Steps:**
  1. Try to redeem £10
- **Status:** Pass

#### TC-083: Payout summary for one week (every kind of row)

- **Area:** Payout summary & settlement
- **Test data:** New week, Store A: PRD-01 delivery by card · PRD-01 offline · VCH-M150 by card · refund of an earlier PRD-01 delivery order · VCH-1D (treasury £92.40) expires unused
- **Steps:**
  1. Create all five events in the same week
  2. Close the week
  3. Open Payout Summary and check Order, Voucher, Ryse and Hotel payout
- **Status:** Pending
- **Notes:** Not executable: resending the Repayd payment confirmation (webhook) is not possible from Ryse admin. Observation (22 Dec, Payouts > Orders, week of 21/12): duplicate rows exist for the same order item - NHP-4QP6-289615 item 19876 (Order x2), NHP-4IZE-937275 item 19868 (Order x2), NHP-4IZE-397857 item 19859 (Order x2), NHP-4IZE-039637 item 19858 (Order x2), NHP-4IZE-313795 item 19834 (Refund - Full x2, -100 each). These are other testers' orders; cause not confirmed, but this is the duplicate-row pattern the case guards against.

#### TC-084: Card capture lands in hotel pay-in with two fee debits

- **Area:** Payout summary & settlement
- **Test data:** Store A · 1 × PRD-01 · Delivery £10 · Card
- **Steps:**
  1. Place the order
  2. Open the Repayd pay-in ledger for Store A
  3. Check the capture, the gateway fee debit and the Ryse fee debit
- **Status:** Pending
- **Notes:** Not executable: needs a Store A hotel (property) admin login; only the pratham.pandey admin account was used (it sees Order Payout, Voucher Payout, Net / Hotel Payout, Hotel Payout Status, Ryse Payout and Ryse Payout Status).

#### TC-085: Ryse fee moved to the Ryse payout channel

- **Area:** Payout summary & settlement
- **Test data:** Order from the case above
- **Steps:**
  1. Open the Repayd Ryse payout channel
  2. Check the Ryse fee transfer for the order
- **Status:** Pass
- **Notes:** Payouts > Orders tab, filter 'Week of 21/12/2026', Export CSV > CSV (22 Dec). CSV has 51 data rows with the same 16 columns as the screen; the screen / tab data for the same filter has 51 rows (count 51); sum of hotel_payout: CSV -1,361.69 = screen -1,361.69; row values (order id, type, item, amounts) match one to one, including the duplicate rows noted under TC-099. Export format options: CSV, PDF, 'Export visible columns only'. Note: the tiles above the table show 0 for the week, so only rows can be compared (tiles - see TC-097).

#### TC-086: Voucher treasury held in pay-in until redemption

- **Area:** Payout summary & settlement
- **Test data:** Store A · 1 × VCH-M100 by card
- **Steps:**
  1. Buy the voucher
  2. Check the treasury stays in pay-in
  3. Redeem £50
  4. Check the released amount moves at the next sweep
- **Status:** Pending
- **Notes:** Not executable in this run: needs orders placed at 23:59 Sunday and 00:01 Monday and a manual run / rerun of the summary job (no admin control for the job; summary job not running on staging).

#### TC-087: Sweep pay-in to the hotel payout channel on schedule

- **Area:** Payout summary & settlement
- **Test data:** Store A · weekly payout · card orders in the week
- **Steps:**
  1. Wait for the week to close
  2. Check the sweep from pay-in to the hotel payout channel
- **Status:** Pending
- **Notes:** Payout summary for the week of 14/12/2026 is built only after the week closes (doc: one summary per hotel per period, built once; staging period filter offers only 'Week of 14/12/2026', tiles show 0 while the week is open). Sweep runs at the hotel's payout frequency after the week closes (week ends 20 Dec 2026). Repayd pay-in / payout-channel ledgers are not visible in Ryse admin and no Repayd dashboard access was available in this run.

#### TC-088: Hotel payout channel to hotel bank

- **Area:** Payout summary & settlement
- **Test data:** After the sweep above
- **Steps:**
  1. Check the transfer from the hotel payout channel to the hotel bank account
- **Status:** Pending
- **Notes:** Depends on TC-087 sweep (after 20 Dec 2026); hotel payout channel -> hotel bank transfer is in Repayd. Repayd pay-in / payout-channel ledgers are not visible in Ryse admin and no Repayd dashboard access was available in this run.

#### TC-089: Expiry Ryse share settled in the next payout cycle

- **Area:** Payout summary & settlement
- **Test data:** VCH-1D bought by card, expired unused
- **Steps:**
  1. Check no money moves at expiry
  2. Run the next payout cycle
  3. Check the Ryse share moves to the Ryse payout channel
- **Status:** Pending
- **Notes:** VCH-1D bought by card (NHP-3GEI-856391, 3 vouchers, treasury 94.07 each) expired on 17 Dec 2026: Vouchers tab shows Expired - Ryse (share 30, payout 30, Send to Ryse) and Expired - Property (share 70, payout 70, To Property) per voucher. Payout cycle has not run yet, so the settlement step is Pending. Observation for the formula: doc Ryse share = 30% x treasury left = 30% x 94.07 = 28.22 and hotel share 65.85; system splits the face value (30 / 70 of 100), total 100 > 94.07 treasury held.
- **Order ID / Unique ID:** NHP-3GEI-856391

#### TC-090: Refund debits pay-in; gateway fee stays with the hotel

- **Area:** Payout summary & settlement
- **Test data:** PRD-01 with delivery paid by card, refunded in full
- **Steps:**
  1. Refund the order
  2. Check the pay-in debit and the hotel payout for the week
- **Status:** Pending

#### TC-091: Offline Ryse fee recovered from the next payout

- **Area:** Payout summary & settlement
- **Test data:** Store A · Admin offline order · 1 × PRD-01 (delivery)
- **Steps:**
  1. Approve the offline order
  2. Run the next payout cycle
  3. Check the Ryse fee is settled from the hotel payout
- **Status:** Pending
- **Notes:** Offline order NHP-3O4A-734533 (TC-059) approved: order row Hotel payout -4.00 (Ryse fee not deducted at capture) - correct. Recovery from the next hotel payout happens in the payout cycle after the week closes (20 Dec 2026) - Pending.
- **Order ID / Unique ID:** NHP-3O4A-734533

#### TC-092: Offline voucher expiry share recovered from a later payout

- **Area:** Payout summary & settlement
- **Test data:** VCH-1D sold offline, expired unused
- **Steps:**
  1. Let the expiry job run
  2. Run the next payout cycle
  3. Check the Ryse share is settled from the hotel payout
- **Status:** Pending
- **Notes:** Offline VCH-1D (NHP-3GEI-372162) expired on 17 Dec 2026: Expired - Ryse row share 30 (payout 0, Send to Ryse) and Expired - Property row share 70 (payout 0). Doc: offline Ryse share = 30% x unused Item Base = 30.00, settled from a later hotel payout - share amount matches; settlement awaits the payout cycle after 20 Dec 2026. Note: the Ryse row Payout column shows 0 while the online Ryse row shows 30 - check that the summary's Ryse Payout includes the offline 30.
- **Order ID / Unique ID:** NHP-3GEI-372162

#### TC-094: Negative week carried forward

- **Area:** Payout summary & settlement
- **Test data:** Store A · week 2: only a £70 refund and one offline PRD-01 order · week 3: card orders
- **Steps:**
  1. Close week 2
  2. Close week 3 and run the payout cycle
  3. Check what is settled for week 2 and week 3
- **Status:** Pending
- **Notes:** Needs three closed weekly periods (week 2 with only a refund + offline order, week 3 card orders). Only the week of 14/12/2026 exists on staging and it closes on 20 Dec 2026.

#### TC-095: Below-minimum payout stays pending

- **Area:** Payout summary & settlement
- **Test data:** Store A · minimum £50 · a week with a small hotel payout (e.g. one PRD-03 order)
- **Steps:**
  1. Close the week and run the payout cycle
  2. Check the hotel status and the next cycle
- **Status:** Pending
- **Notes:** Payout summary for the week of 14/12/2026 is built only after the week closes (doc: one summary per hotel per period, built once; staging period filter offers only 'Week of 14/12/2026', tiles show 0 while the week is open). Also needs the hotel minimum payout (GBP 50) configured and a week with only a small payout; checked after the week closes.

#### TC-096: End-of-cycle reconciliation

- **Area:** Payout summary & settlement
- **Test data:** Any completed payout cycle
- **Steps:**
  1. Compare pay-in, Ryse channel and hotel bank transfers with the Payout Summary
- **Status:** Pending
- **Notes:** No completed payout cycle yet (first period, week of 14/12/2026, closes 20 Dec 2026). Repayd pay-in / payout-channel ledgers are not visible in Ryse admin and no Repayd dashboard access was available in this run.

#### TC-097: Payouts tiles equal the sum of rows

- **Area:** Payout summary & settlement
- **Test data:** Any closed week
- **Steps:**
  1. Export the week's CSV
  2. Add up the rows and compare with each tile
- **Status:** Pending
- **Notes:** Payout summary for the week of 14/12/2026 is built only after the week closes (doc: one summary per hotel per period, built once; staging period filter offers only 'Week of 14/12/2026', tiles show 0 while the week is open). Today (17 Dec) the week's Orders and Vouchers tabs already hold rows but Order Payout, Voucher Payout, Net / Hotel Payout and Ryse Payout tiles all show 0 with status Pending - consistent with the summary not built yet. Re-check after 20 Dec: export CSV and compare row sums with each tile.

#### TC-099: Duplicate payment confirmation creates no duplicate rows

- **Area:** Process checks
- **Test data:** Store A · 1 × PRD-01 · Delivery · Card
- **Steps:**
  1. Place the order
  2. Resend the Repayd payment confirmation (webhook)
  3. Admin > Payouts > Orders tab, search the order ID
- **Status:** Pending
- **Notes:** Pending - not executed in this run (scope limited to voucher cases as instructed).

#### TC-100: Order item payouts hidden from property users

- **Area:** Process checks
- **Test data:** Store A hotel admin login
- **Steps:**
  1. Open Payouts as the hotel admin
  2. Check the columns and rows shown
- **Status:** Pending
- **Notes:** Pending - not executed in this run (scope limited to voucher cases as instructed).

#### TC-101: CSV export totals equal the screen

- **Area:** Process checks
- **Test data:** Any filtered Payouts view
- **Steps:**
  1. Export CSV
  2. Compare rows and totals with the screen
- **Status:** Pending
- **Notes:** Pending - not executed in this run (scope limited to voucher cases as instructed).

#### TC-102: Batch job rerun and week boundary

- **Area:** Process checks
- **Test data:** Store A · one order at 23:59 Sunday and one at 00:01 Monday
- **Steps:**
  1. Place both orders
  2. Run the summary job, then run it again
  3. Check which week each order is in and that no rows are duplicated
- **Status:** Pending
- **Notes:** Pending - not executed in this run (scope limited to voucher cases as instructed).

### Sheet: Dropdown options (hidden)

Pass, Fail, Pending, Not run

### Sheet: Expected Payout

Expected payout as per testing sheet logic and given config

Config: Tax 10% (exclusive), SC 5%, Ryse fee 4% of item base (incl. SC, excl. tax), Gateway 3.5% + GBP 0.10 per order (split by item value), Expiry split 70% hotel / 30% Ryse. Treasury = amount paid for item - Ryse fee - gateway fee. Card voucher: hotel payout 0 at sale. Offline: hotel payout = -Ryse fee. Complimentary: no fee, no payout. Rounding: 2 decimals half up; when a gateway split leaves a penny over, the last row carries it (doc V6).

| Row | Test case | Order ID / Unique ID | Item | Qty | Item price (GBP) | Service charge | Item base (price+SC) | Tax | Paid per item | Gateway fee per item (3.5%+0.10) | Ryse fee (4% of base) | Expected treasury | Expected hotel payout at sale |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4 | TC-014 | NHP-3GEI-499652 | VCH-M150OV | 1 | 150 | 0 | 150 | 0 | 150 | 5.35 | 6 | 138.65 | 0 |
| 5 | TC-015 | NHP-3GEI-643380 | VCH-M100 | 1 | 100 | 0 | 100 | 0 | 100 | 3.6 | 4 | 92.4 | 0 |
| 6 | TC-016 | NHP-3GEI-268297 | VCH-S100-60 (SC on) | 1 | 100 | 5 | 105 | 10.5 | 115.5 | 4.14 | 4.2 | 107.16 | 0 |
| 7 | TC-017 | NHP-3GEI-410151 | VCH-SN100 (SC off) | 1 | 100 | 0 | 100 | 10 | 110 | 3.95 | 4 | 102.05 | 0 |
| 8 | TC-018 | NHP-3GEI-632622 | VCH-S150-90 (SC on) | 1 | 150 | 7.5 | 157.5 | 15.75 | 173.25 | 6.16 | 6.3 | 160.79 | 0 |
| 9 | TC-019 | NHP-3GEI-516820 | VCH-M100 + TST20 (20% off) | 1 | 100 | 0 | 100 | 0 | 80 | 2.9 | 3.2 | 73.9 | 0 |
| 10 | TC-020 | NHP-3GEI-365808 | VCH-M50 (1 of 3) | 1 | 50 | 0 | 50 | 0 | 50 | 1.78 | 2 | 46.22 | 0 |
| 11 | TC-020 | NHP-3GEI-365808 | VCH-M50 (2 of 3) | 1 | 50 | 0 | 50 | 0 | 50 | 1.78 | 2 | 46.22 | 0 |
| 12 | TC-020 | NHP-3GEI-365808 | VCH-M50 (3 of 3) | 1 | 50 | 0 | 50 | 0 | 50 | 1.79 | 2 | 46.21 | 0 |
| 13 | TC-021 | NHP-3GEI-692129 | VCH-M100 offline | 1 | 100 | 0 | 100 | 0 | 100 | 0 | 4 | 0 | -4 |
| 14 | TC-022 | NHP-3GEI-575100 | Complimentary voucher | 1 | 100 | 0 | 100 | 0 | 0 | 0 | 0 | 0 | 0 |
| 15 | TC-026 | NHP-3GEI-649610 | Complimentary voucher | 1 | 100 | 0 | 100 | 0 | 0 | 0 | 0 | 0 | 0 |
| 16 | TC-026 | NHP-3GEI-649610 | Complimentary voucher | 1 | 100 | 0 | 100 | 0 | 0 | 0 | 0 | 0 | 0 |
| 17 | TC-043 | NHP-3GEI-938246 | Complimentary voucher | 1 | 100 | 0 | 100 | 0 | 0 | 0 | 0 | 0 | 0 |
| 18 | TC-023 | NHP-3GEI-995580 | Complimentary (rejected) | 1 | 100 | 0 | 100 | 0 | 0 | 0 | 0 | 0 | 0 - no voucher, status Rejected |
| 19 | TC-025 | NHP-3GEI-021537 | VCH-SP100 (face 100, special 90) | 1 | 90 | 0 | 90 | 0 | 90 | 3.25 | 3.6 | 83.15 | 0 |
| 20 | TC-030 | NHP-3GEI-108522 | VCH-M100 (for redemption) | 1 | 100 | 0 | 100 | 0 | 100 | 3.6 | 4 | 92.4 | 0 |
| 21 | TC-033 | NHP-3GEI-232609 | VCH-SU100 (for redemption) | 1 | 100 | 0 | 100 | 0 | 100 | 3.6 | 4 | 92.4 | 0 |
| 22 | TC-037 | NHP-3GEI-864848 | VCH-M150OV (for redemption) | 1 | 150 | 0 | 150 | 0 | 150 | 5.35 | 6 | 138.65 | 0 |
| 23 | TC-040/041/045 | NHP-3GEI-856391 | VCH-1D (1 of 3) | 1 | 100 | 0 | 100 | 0 | 100 | 3.53 | 4 | 92.47 | 0 |
| 24 | TC-040/041/045 | NHP-3GEI-856391 | VCH-1D (2 of 3) | 1 | 100 | 0 | 100 | 0 | 100 | 3.53 | 4 | 92.47 | 0 |
| 25 | TC-040/041/045 | NHP-3GEI-856391 | VCH-1D (3 of 3) | 1 | 100 | 0 | 100 | 0 | 100 | 3.54 | 4 | 92.46 | 0 |
| 26 | TC-042 | NHP-3GEI-372162 | VCH-1D offline | 1 | 100 | 0 | 100 | 0 | 100 | 0 | 4 | 0 | -4 |

Formulas behind these results:

| Cell | Formula | Result |
|---|---|---|
| G4 | `=E4+F4` | 150 |
| J4 | `=ROUND((150*0.035+0.1)*I4/150,2)` | 5.35 |
| K4 | `=ROUND(150*0.04,2)` | 6 |
| L4 | `=I4-J4-K4` | 138.65 |
| G5 | `=E5+F5` | 100 |
| J5 | `=ROUND((100*0.035+0.1)*I5/100,2)` | 3.6 |
| K5 | `=ROUND(100*0.04,2)` | 4 |
| L5 | `=I5-J5-K5` | 92.4 |
| G6 | `=E6+F6` | 105 |
| J6 | `=ROUND((115.5*0.035+0.1)*I6/115.5,2)` | 4.14 |
| K6 | `=ROUND(105*0.04,2)` | 4.2 |
| L6 | `=I6-J6-K6` | 107.16 |
| G7 | `=E7+F7` | 100 |
| J7 | `=ROUND((110*0.035+0.1)*I7/110,2)` | 3.95 |
| K7 | `=ROUND(100*0.04,2)` | 4 |
| L7 | `=I7-J7-K7` | 102.05 |
| G8 | `=E8+F8` | 157.5 |
| J8 | `=ROUND((173.25*0.035+0.1)*I8/173.25,2)` | 6.16 |
| K8 | `=ROUND(157.5*0.04,2)` | 6.3 |
| L8 | `=I8-J8-K8` | 160.79 |
| G9 | `=E9+F9` | 100 |
| J9 | `=ROUND((80*0.035+0.1)*I9/80,2)` | 2.9 |
| K9 | `=ROUND(80*0.04,2)` | 3.2 |
| L9 | `=I9-J9-K9` | 73.9 |
| G10 | `=E10+F10` | 50 |
| J10 | `=ROUND((150*0.035+0.1)*I10/150,2)` | 1.78 |
| K10 | `=ROUND(50*0.04,2)` | 2 |
| L10 | `=I10-J10-K10` | 46.22 |
| G11 | `=E11+F11` | 50 |
| J11 | `=ROUND((150*0.035+0.1)*I11/150,2)` | 1.78 |
| K11 | `=ROUND(50*0.04,2)` | 2 |
| L11 | `=I11-J11-K11` | 46.22 |
| G12 | `=E12+F12` | 50 |
| J12 | `=ROUND(150*0.035+0.1,2)-J10-J11` | 1.79 |
| K12 | `=ROUND(50*0.04,2)` | 2 |
| L12 | `=I12-J12-K12` | 46.21 |
| G13 | `=E13+F13` | 100 |
| K13 | `=ROUND(G13*0.04,2)` | 4 |
| M13 | `=-K13` | -4 |
| G14 | `=E14+F14` | 100 |
| G15 | `=E15+F15` | 100 |
| G16 | `=E16+F16` | 100 |
| G17 | `=E17+F17` | 100 |
| G18 | `=E18+F18` | 100 |
| G19 | `=E19+F19` | 90 |
| J19 | `=ROUND((90*0.035+0.1)*I19/90,2)` | 3.25 |
| K19 | `=ROUND(90*0.04,2)` | 3.6 |
| L19 | `=I19-J19-K19` | 83.15 |
| G20 | `=E20+F20` | 100 |
| J20 | `=ROUND((100*0.035+0.1)*I20/100,2)` | 3.6 |
| K20 | `=ROUND(100*0.04,2)` | 4 |
| L20 | `=I20-J20-K20` | 92.4 |
| G21 | `=E21+F21` | 100 |
| J21 | `=ROUND((100*0.035+0.1)*I21/100,2)` | 3.6 |
| K21 | `=ROUND(100*0.04,2)` | 4 |
| L21 | `=I21-J21-K21` | 92.4 |
| G22 | `=E22+F22` | 150 |
| J22 | `=ROUND((150*0.035+0.1)*I22/150,2)` | 5.35 |
| K22 | `=ROUND(150*0.04,2)` | 6 |
| L22 | `=I22-J22-K22` | 138.65 |
| G23 | `=E23+F23` | 100 |
| J23 | `=ROUND((300*0.035+0.1)*I23/300,2)` | 3.53 |
| K23 | `=ROUND(100*0.04,2)` | 4 |
| L23 | `=I23-J23-K23` | 92.47 |
| G24 | `=E24+F24` | 100 |
| J24 | `=ROUND((300*0.035+0.1)*I24/300,2)` | 3.53 |
| K24 | `=ROUND(100*0.04,2)` | 4 |
| L24 | `=I24-J24-K24` | 92.47 |
| G25 | `=E25+F25` | 100 |
| J25 | `=ROUND(300*0.035+0.1,2)-J23-J24` | 3.54 |
| K25 | `=ROUND(100*0.04,2)` | 4 |
| L25 | `=I25-J25-K25` | 92.46 |
| G26 | `=E26+F26` | 100 |
| K26 | `=ROUND(G26*0.04,2)` | 4 |
| M26 | `=-K26` | -4 |

#### Voucher redemption - expected (sheet logic: payout proportional to amount redeemed, last redemption takes remaining treasury)

| Row | Test case | Order ID / Unique ID | Voucher | Base value | Expected treasury at sale (sheet) | Redeemed amount | Expected payout = treasury x redeemed / base | Expected balance after | Expected voucher status |
|---|---|---|---|---|---|---|---|---|---|
| 31 | TC-028 | NHP-3GEI-499652 | VCH-M150OV | 150 | 138.65 | 50 | 46.22 | 100 | Active |
| 32 | TC-029 | NHP-3GEI-499652 | VCH-M150OV | 150 | 138.65 | 100 | 92.43 | 0 | Redeemed |
| 33 | TC-030 | NHP-3GEI-108522 | VCH-M100 | 100 | 92.4 | 25 | 23.1 | 75 | Active |
| 34 | TC-031 | NHP-3GEI-864848 | VCH-M150OV | 150 | 138.65 | 160 | 0 | 150 | Blocked - amount exceeds balance |
| 35 | TC-032 | NHP-3GEI-108522 | VCH-M100 | 100 | 92.4 | 75 | 69.3 | 0 | Redeemed |
| 36 | TC-033 | NHP-3GEI-232609 | VCH-SU100 (single use) | 100 | 92.4 | 60 | 55.44 | 0 | Redeemed - GBP 40 forfeited |
| 37 | TC-034 | NHP-3GEI-692129 | VCH-M100 offline | 100 | 0 | 100 | 0 | 0 | Redeemed - no treasury payout |
| 38 | TC-035 | NHP-3GEI-575100 | Complimentary VCH-M100 | 100 | 0 | 100 | 0 | 0 | Redeemed - no payout |
| 39 | TC-036 | NHP-3GEI-643380 | VCH-M100 | 100 | 92.4 | 100 | 92.4 | 0 | Redeemed |
| 40 | TC-037 | NHP-3GEI-864848 | VCH-M150OV | 150 | 138.65 | 30 | 27.73 | 120 | Active |
| 41 | TC-037 | NHP-3GEI-864848 | VCH-M150OV | 150 | 138.65 | 70 | 64.7 | 50 | Active |
| 42 | TC-037 | NHP-3GEI-864848 | VCH-M150OV | 150 | 138.65 | 50 | 46.22 | 0 | Redeemed |
| 43 | TC-038 | NHP-3GEI-516820 | VCH-M100 promo (paid 80) | 100 | 73.9 | 100 | 73.9 | 0 | Redeemed |

Formulas behind these results:

| Cell | Formula | Result |
|---|---|---|
| G31 | `=ROUND(138.65*F31/D31,2)` | 46.22 |
| G32 | `=138.65-G31` | 92.43 |
| G33 | `=ROUND(92.4*F33/D33,2)` | 23.1 |
| G35 | `=92.4-G33` | 69.3 |
| G36 | `=ROUND(92.4*F36/D36,2)` | 55.44 |
| G39 | `=ROUND(92.4*F39/D39,2)` | 92.4 |
| G40 | `=ROUND(138.65*F40/D40,2)` | 27.73 |
| G41 | `=ROUND(138.65*F41/D41,2)` | 64.7 |
| G42 | `=138.65-G40-G41` | 46.22 |
| G43 | `=ROUND(73.9*F43/D43,2)` | 73.9 |

#### Pay with voucher - expected per Formula & Test Reference (doc gateway rate). Card part, gateway and Ryse fee are per item; the voucher used releases its treasury as a redemption.

| Row | Test case | Order ID / Unique ID | Items | Order Gross | Voucher used (code) | Voucher amount | Card / offline part | Item Base Price (full) | Collected by Ryse (card part) | Gateway fee (doc 3.5% x card + 0.10) | Ryse fee (4% x full Item Base) | Expected order row payout / new voucher treasury | Expected voucher Redeemed row payout (amount / face x treasury) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 48 | TC-049 | NHP-3O4A-580787 | PRD-01 | 110 | VCH-M50 221546102403 (face 50, treasury 47.02) | 50 | 60 card | 100 | 60 | 2.2 | 4 | 53.8 | 47.02 |
| 49 | TC-050 | NHP-3O4A-806410 | PRD-01 | 110 | VCH-M50 726947648531 (face 50, treasury 47.02) | 50 | 60 offline | 100 | 0 | 0 | 4 | -4 | 47.02 |
| 50 | TC-051 | NHP-3O4A-196816 | PRD-01 | 110 | VCH-S150-90 808109626883 (face 150, treasury 162.82) | 110 | 0 | 100 | 0 | 0 | 4 | -4 | 119.4 |
| 51 | TC-052 | NHP-3O4A-446969 | VCH-M100 (buy) | 100 | VCH-SP100 423213492725 (face 100, treasury 84.59) | 96 | 4 card | 100 | 4 | 0.24 | 4 | -0.24 | 81.21 |
| 52 | TC-053 | NHP-3O4A-761705 | PRD-01 (row 1 of 2) | 220 | VCH-SN100 309018884010 (face 100, treasury 103.81) - 100 actually used | 100 | 120 card | 100 | 60 | 2.15 | 4 | 53.85 | 103.81 |
| 53 | TC-053 | NHP-3O4A-761705 | PRD-01 (row 2 of 2) | 220 | (same voucher) |  |  | 100 | 60 | 2.15 | 4 | 53.85 |  |
| 54 | TC-054 | NHP-3O4A-586600 | VCH-M100 (buy) | 100 | VCH-M50 833328928563 (face 50, treasury 47.02) | 30 | 70 card | 100 | 70 | 2.55 | 4 | 63.45 | 28.21 |
| 55 | TC-057 | NHP-3O4A-847386 | PRD-01 + VCH-M100 + VCH-S100-60 | 325.5 | VCH-S100-60 676285714215 (face 100, treasury 108.52) | 100 | 225.50 card (pending) | 100 / 100 / 105 | card 225.50 split by Item Gross 110 / 100 / 115.50 | 7.99 | 4.00 / 4.00 / 4.20 | pending payment | 108.52 |
| 56 | TC-058 | NHP-3O4A-806350 | VCH-M150OV (buy) | 150 | VCH-M150 074306073268 (face 150, treasury 155.76) | 150 | 0 | 150 | 0 | 0 | 6 | -6 | 155.76 |

Formulas behind these results:

| Cell | Formula | Result |
|---|---|---|
| J48 | `=ROUND(60*0.035+0.1,2)` | 2.2 |
| L48 | `=I48-J48-K48` | 53.8 |
| M48 | `=ROUND(50/50*47.02,2)` | 47.02 |
| L49 | `=-K49` | -4 |
| M49 | `=ROUND(50/50*47.02,2)` | 47.02 |
| L50 | `=-K50` | -4 |
| M50 | `=ROUND(110/150*162.82,2)` | 119.4 |
| J51 | `=ROUND(4*0.035+0.1,2)` | 0.24 |
| L51 | `=I51-J51-K51` | -0.24 |
| M51 | `=ROUND(96/100*84.59,2)` | 81.21 |
| I52 | `=ROUND(120*110/220,2)` | 60 |
| J52 | `=ROUND((120*0.035+0.1)*110/220,2)` | 2.15 |
| L52 | `=I52-J52-K52` | 53.85 |
| M52 | `=ROUND(100/100*103.81,2)` | 103.81 |
| I53 | `=ROUND(120*110/220,2)` | 60 |
| J53 | `=ROUND(120*0.035+0.1,2)-J52` | 2.15 |
| L53 | `=I53-J53-K53` | 53.85 |
| J54 | `=ROUND(70*0.035+0.1,2)` | 2.55 |
| L54 | `=I54-J54-K54` | 63.45 |
| M54 | `=ROUND(30/50*47.02,2)` | 28.21 |
| J55 | `=ROUND(225.5*0.035+0.1,2)` | 7.99 |
| M55 | `=ROUND(100/100*108.52,2)` | 108.52 |
| L56 | `=I56-J56-K56` | -6 |
| M56 | `=ROUND(150/150*155.76,2)` | 155.76 |

#### Product orders (TC-001 to TC-013) - expected per Formula & Test Reference (doc gateway rate 3.5% + 0.10). Delivery GBP 10 is charged per product line on staging, so it is shown per row.

| Row | Test case | Order ID / Unique ID | Item | Item Base Price (price after discount + SC) | Tax (10% x Item Base) | Shipment fee | Tax on shipment (10%) | Item Gross (base + tax + ship + ship tax) | Order Gross / card paid | Collected by Ryse (card x Item Gross / Order Gross) | Order gateway fee (doc 3.5% x card + 0.10) | Gateway share (by Item Gross; leftover penny on last row) | Ryse fee (4% x Item Base) | Expected Hotel payout |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 61 | TC-001 / 003 / 006 | NHP-3O4A-283534 | PRD-01 | 100 | 10 | 10 | 1 | 121 | 121 | 121 | 4.34 | 4.34 | 4 | 112.66 |
| 62 | TC-005 | NHP-3O4A-811824 | PRD-05 line 1 (SC 5%) | 105 | 10.5 | 10 | 1 | 126.5 | 253 | 126.5 | 8.96 | 4.48 | 4.2 | 117.82 |
| 63 | TC-005 | NHP-3O4A-811824 | PRD-05 line 2 (SC 5%) | 105 | 10.5 | 10 | 1 | 126.5 | 253 | 126.5 | 8.96 | 4.48 | 4.2 | 117.82 |
| 64 | TC-007 | NHP-3O4A-873416 | PRD-05 (SC 5%) | 105 | 10.5 | 10 | 1 | 126.5 | 126.5 | 126.5 | 4.53 | 4.53 | 4.2 | 117.77 |
| 65 | TC-009 | NHP-3O4A-633744 | PRD-06 (special 90) | 90 | 9 | 10 | 1 | 110 | 110 | 110 | 3.95 | 3.95 | 3.6 | 102.45 |
| 66 | TC-010 / 012 | NHP-3O4A-372951 | PRD-01 | 100 | 10 | 10 | 1 | 121 | 187 | 121 | 6.65 | 4.3 | 4 | 112.7 |
| 67 | TC-010 / 012 | NHP-3O4A-372951 | PRD-02 | 50 | 5 | 10 | 1 | 66 | 187 | 66 | 6.65 | 2.35 | 2 | 61.65 |
| 68 | TC-013 | NHP-3O4A-152653 | PRD-03 line 1 | 20 | 2 | 10 | 1 | 33 | 99 | 33 | 3.57 | 1.19 | 0.8 | 31.01 |
| 69 | TC-013 | NHP-3O4A-152653 | PRD-03 line 2 | 20 | 2 | 10 | 1 | 33 | 99 | 33 | 3.57 | 1.19 | 0.8 | 31.01 |
| 70 | TC-013 | NHP-3O4A-152653 | PRD-03 line 3 | 20 | 2 | 10 | 1 | 33 | 99 | 33 | 3.57 | 1.19 | 0.8 | 31.01 |

Formulas behind these results:

| Cell | Formula | Result |
|---|---|---|
| E61 | `=ROUND(D61*0.1,2)` | 10 |
| G61 | `=ROUND(F61*0.1,2)` | 1 |
| H61 | `=D61+E61+F61+G61` | 121 |
| J61 | `=ROUND(I61*H61/I61,2)` | 121 |
| K61 | `=ROUND(I61*0.035+0.1,2)` | 4.34 |
| L61 | `=ROUND(K61*H61/I61,2)` | 4.34 |
| M61 | `=ROUND(D61*0.04,2)` | 4 |
| N61 | `=J61-L61-M61` | 112.66 |
| E62 | `=ROUND(D62*0.1,2)` | 10.5 |
| G62 | `=ROUND(F62*0.1,2)` | 1 |
| H62 | `=D62+E62+F62+G62` | 126.5 |
| J62 | `=ROUND(I62*H62/I62,2)` | 126.5 |
| K62 | `=ROUND(I62*0.035+0.1,2)` | 8.96 |
| L62 | `=ROUND(K62*H62/I62,2)` | 4.48 |
| M62 | `=ROUND(D62*0.04,2)` | 4.2 |
| N62 | `=J62-L62-M62` | 117.82 |
| E63 | `=ROUND(D63*0.1,2)` | 10.5 |
| G63 | `=ROUND(F63*0.1,2)` | 1 |
| H63 | `=D63+E63+F63+G63` | 126.5 |
| J63 | `=ROUND(I63*H63/I63,2)` | 126.5 |
| K63 | `=ROUND(I63*0.035+0.1,2)` | 8.96 |
| L63 | `=K63-SUM(L62)` | 4.48 |
| M63 | `=ROUND(D63*0.04,2)` | 4.2 |
| N63 | `=J63-L63-M63` | 117.82 |
| E64 | `=ROUND(D64*0.1,2)` | 10.5 |
| G64 | `=ROUND(F64*0.1,2)` | 1 |
| H64 | `=D64+E64+F64+G64` | 126.5 |
| J64 | `=ROUND(I64*H64/I64,2)` | 126.5 |
| K64 | `=ROUND(I64*0.035+0.1,2)` | 4.53 |
| L64 | `=ROUND(K64*H64/I64,2)` | 4.53 |
| M64 | `=ROUND(D64*0.04,2)` | 4.2 |
| N64 | `=J64-L64-M64` | 117.77 |
| E65 | `=ROUND(D65*0.1,2)` | 9 |
| G65 | `=ROUND(F65*0.1,2)` | 1 |
| H65 | `=D65+E65+F65+G65` | 110 |
| J65 | `=ROUND(I65*H65/I65,2)` | 110 |
| K65 | `=ROUND(I65*0.035+0.1,2)` | 3.95 |
| L65 | `=ROUND(K65*H65/I65,2)` | 3.95 |
| M65 | `=ROUND(D65*0.04,2)` | 3.6 |
| N65 | `=J65-L65-M65` | 102.45 |
| E66 | `=ROUND(D66*0.1,2)` | 10 |
| G66 | `=ROUND(F66*0.1,2)` | 1 |
| H66 | `=D66+E66+F66+G66` | 121 |
| J66 | `=ROUND(I66*H66/I66,2)` | 121 |
| K66 | `=ROUND(I66*0.035+0.1,2)` | 6.65 |
| L66 | `=ROUND(K66*H66/I66,2)` | 4.3 |
| M66 | `=ROUND(D66*0.04,2)` | 4 |
| N66 | `=J66-L66-M66` | 112.7 |
| E67 | `=ROUND(D67*0.1,2)` | 5 |
| G67 | `=ROUND(F67*0.1,2)` | 1 |
| H67 | `=D67+E67+F67+G67` | 66 |
| J67 | `=ROUND(I67*H67/I67,2)` | 66 |
| K67 | `=ROUND(I67*0.035+0.1,2)` | 6.65 |
| L67 | `=K67-SUM(L66)` | 2.35 |
| M67 | `=ROUND(D67*0.04,2)` | 2 |
| N67 | `=J67-L67-M67` | 61.65 |
| E68 | `=ROUND(D68*0.1,2)` | 2 |
| G68 | `=ROUND(F68*0.1,2)` | 1 |
| H68 | `=D68+E68+F68+G68` | 33 |
| J68 | `=ROUND(I68*H68/I68,2)` | 33 |
| K68 | `=ROUND(I68*0.035+0.1,2)` | 3.57 |
| L68 | `=ROUND(K68*H68/I68,2)` | 1.19 |
| M68 | `=ROUND(D68*0.04,2)` | 0.8 |
| N68 | `=J68-L68-M68` | 31.01 |
| E69 | `=ROUND(D69*0.1,2)` | 2 |
| G69 | `=ROUND(F69*0.1,2)` | 1 |
| H69 | `=D69+E69+F69+G69` | 33 |
| J69 | `=ROUND(I69*H69/I69,2)` | 33 |
| K69 | `=ROUND(I69*0.035+0.1,2)` | 3.57 |
| L69 | `=ROUND(K69*H69/I69,2)` | 1.19 |
| M69 | `=ROUND(D69*0.04,2)` | 0.8 |
| N69 | `=J69-L69-M69` | 31.01 |
| E70 | `=ROUND(D70*0.1,2)` | 2 |
| G70 | `=ROUND(F70*0.1,2)` | 1 |
| H70 | `=D70+E70+F70+G70` | 33 |
| J70 | `=ROUND(I70*H70/I70,2)` | 33 |
| K70 | `=ROUND(I70*0.035+0.1,2)` | 3.57 |
| L70 | `=K70-SUM(L68:L69)` | 1.19 |
| M70 | `=ROUND(D70*0.04,2)` | 0.8 |
| N70 | `=J70-L70-M70` | 31.01 |

#### Order types (TC-059 to TC-064) - expected per Formula & Test Reference

| Row | Test case | Order ID / Unique ID | Item | Payment | Item Base Price | Tax | Shipment + tax | Item Gross | Collected by Ryse | Gateway fee | Ryse fee (4% x Item Base) | Expected Hotel payout (order row) | Expected Vouchers tab Issued row (treasury / payout) |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 75 | TC-059 / 091 | NHP-3O4A-734533 | PRD-01 | Offline (bank ref) | 100 | 10 | 11 | 121 | 0 | 0 | 4 | -4 | - |
| 76 | TC-064 | NHP-3O4A-427359 | PRD-01 | Offline | 100 | 10 | 11 | 121 | 0 | 0 | 4 | -4 | - |
| 77 | TC-064 | NHP-3O4A-427359 | VCH-M100 | Offline | 100 | 0 | 0 | 100 | 0 | 0 | 4 | -4 | 0 / 0 |
| 78 | TC-064 | NHP-3O4A-427359 | VCH-S100 60 min (SC 5) | Offline | 105 | 10.5 | 0 | 115.5 | 0 | 0 | 4.2 | -4.2 | 0 / 0 |
| 79 | TC-063 | NHP-3O4A-283534 | PRD-01 | Card via payment link | 100 | 10 | 11 | 121 | 121 | 4.34 | 4 | 112.66 | - |

Formulas behind these results:

| Cell | Formula | Result |
|---|---|---|
| J79 | `=ROUND(121*0.035+0.1,2)` | 4.34 |
| L79 | `=I79-J79-K79` | 112.66 |

#### Voucher expiry (TC-040 to TC-048) - expected per Formula & Test Reference

| Row | Test case | Order / voucher | Sale type | Treasury left (or unused base) | Expected Ryse share 30% | Expected hotel share | Expected treasury after | Note |
|---|---|---|---|---|---|---|---|---|
| 84 | TC-040 | 856391 / 13377 (also 13379, 13380) | Card | 94.07 | 28.22 | 65.85 | 0 | E2 |
| 85 | TC-041 | 353845 / 13444 after GBP 25 redeemed | Card | 70.54 | 21.16 | 49.38 | 0 | E3 - pending expiry |
| 86 | TC-042 | 372162 / 13386 | Offline | 100 | 30 | - | 0 | E4 - hotel holds cash, no hotel row |
| 87 | TC-043 | 938246 / 13384 | Complimentary | 0 | 0 | 0 | 0 | E6 - one Expired row, no split |
| 88 | TC-044 | 856391 / 13377 | Card - expired | - | - | - | - | Redemption must be refused |
| 89 | TC-047 | 856391 / 13380 reinstated in week 2 | Card | 94.07 | -28.22 | -65.85 | 94.07 | Reversal rows; treasury restored |
| 90 | TC-048 | 353845 / 13444 reinstated | Card | 70.54 | -21.16 | -49.38 | 70.54 | Then redeem 75 -> payout 70.54 |

Formulas behind these results:

| Cell | Formula | Result |
|---|---|---|
| E84 | `=ROUND(D84*0.3,2)` | 28.22 |
| F84 | `=D84-E84` | 65.85 |
| E85 | `=ROUND(D85*0.3,2)` | 21.16 |
| F85 | `=D85-E85` | 49.38 |
| E86 | `=ROUND(D86*0.3,2)` | 30 |
| E89 | `=-ROUND(D89*0.3,2)` | -28.22 |
| F89 | `=-(D89-ROUND(D89*0.3,2))` | -65.85 |
| E90 | `=-ROUND(D90*0.3,2)` | -21.16 |
| F90 | `=-(D90-ROUND(D90*0.3,2))` | -49.38 |

### Sheet: Actual Payout

Actual values in Payouts section (Orders tab + Vouchers tab), New Hotel Pen, 16 Dec 2026

Columns E-N: values displayed in Payouts (Orders + Vouchers tabs). Columns P-Y: values the Formula & Test Reference formulas give for the same order. Treasury is checked with the displayed gateway fee (column V) because the system gateway rate differs from the doc (column T/W show the doc-rate figures).

| Row | Test case | Order ID / Unique ID | Order item ID | Voucher ID | Face value (Base Value) | Item base price | Tax on item | Item total | Gateway fee | Collected by Ryse | Order row hotel payout | Treasury credit | Ledger Issued row payout | Outcome | Card money received (order) | Doc: Item Base Price (price after discount + SC) | Doc: Tax = 10% x Item Base | Doc: Item Total = Base + Tax | Doc: Collected = card x Item Gross / Order Gross | Doc: Gateway share at doc rate (3.5% + 0.10) | Doc: Ryse fee = 4% x Item Base | Doc: Treasury using displayed gateway fee | Doc: Treasury at doc rate | Doc: Order row payout | Doc: Ledger Issued payout | Formula check result |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 4 | TC-014 | NHP-3GEI-499652 | 18213 | 13371 | 150 | 150 | 0 | 150 | 2.95 | 150 | 0 | 141.05 | 0 | Send to Treasury | 150 | 150 | 0 | 150 | 150 | 5.35 | 6 | 141.05 | 138.65 | 0 | 0 | Correct per formulas \| Gateway: displayed 2.95, doc formula 5.35 |
| 5 | TC-015 | NHP-3GEI-643380 | 18212 | 13370 | 100 | 100 | 0 | 100 | 2 | 100 | 0 | 94 | 0 | Send to Treasury | 100 | 100 | 0 | 100 | 100 | 3.6 | 4 | 94 | 92.4 | 0 | 0 | Correct per formulas \| Gateway: displayed 2, doc formula 3.6 |
| 6 | TC-016 | NHP-3GEI-268297 | 18214 | 13374 | 100 | 105 | 10 | 115 | 2.28 | 115 | 0 | 108.52 | 0 | Send to Treasury | 115.5 | 105 | 10.5 | 115.5 | 115.5 | 4.14 | 4.2 | 109.02 | 107.16 | 0 | 0 | Mismatch: Tax 10 vs 10.5; Item total 115 vs 115.5; Collected 115 vs 115.5; Treasury 108.52 vs 109.02 \| gateway computed on 115.00 instead of 115.50 (2.29 at system rate) \| Gateway: displayed 2.28, doc formula 4.14 |
| 7 | TC-017 | NHP-3GEI-410151 | 18215 | 13368 | 100 | 100 | 10 | 110 | 2.19 | 110 | 0 | 103.81 | 0 | Send to Treasury | 110 | 100 | 10 | 110 | 110 | 3.95 | 4 | 103.81 | 102.05 | 0 | 0 | Correct per formulas \| Gateway: displayed 2.19, doc formula 3.95 |
| 8 | TC-018 | NHP-3GEI-632622 | 18216 | 13369 | 150 | 157.5 | 15 | 172.5 | 3.38 | 172.5 | 0 | 162.82 | 0 | Send to Treasury | 173.25 | 157.5 | 15.75 | 173.25 | 173.25 | 6.16 | 6.3 | 163.57 | 160.79 | 0 | 0 | Mismatch: Tax 15 vs 15.75; Item total 172.5 vs 173.25; Collected 172.5 vs 173.25; Treasury 162.82 vs 163.57 \| gateway computed on 172.50 instead of 173.25 (3.39 at system rate) \| Gateway: displayed 3.38, doc formula 6.16 |
| 9 | TC-019 | NHP-3GEI-516820 | 18222 | 13363 | 100 | 80 | 0 | 80 | 1.62 | 60 | 0 | 55.18 | 0 | Send to Treasury | 80 | 80 | 0 | 80 | 80 | 2.9 | 3.2 | 75.18 | 73.9 | 0 | 0 | Mismatch: Collected 60 vs 80.0; Treasury 55.18 vs 75.18 \| discount deducted twice \| Gateway: displayed 1.62, doc formula 2.9 |
| 10 | TC-020 | NHP-3GEI-365808 | 18218 | 13366 | 50 | 50 | 0 | 50 | 0.98 | 50 | 0 | 47.02 | 0 | Send to Treasury | 150 | 50 | 0 | 50 | 50 | 1.78 | 2 | 47.02 | 46.22 | 0 | 0 | Correct per formulas \| Gateway: displayed 0.98, doc formula 1.78 |
| 11 | TC-020 | NHP-3GEI-365808 | 18219 | 13365 | 50 | 50 | 0 | 50 | 0.98 | 50 | 0 | 47.02 | 0 | Send to Treasury | 150 | 50 | 0 | 50 | 50 | 1.78 | 2 | 47.02 | 46.22 | 0 | 0 | Correct per formulas \| Gateway: displayed 0.98, doc formula 1.78 |
| 12 | TC-020 | NHP-3GEI-365808 | 18220 | 13364 | 50 | 50 | 0 | 50 | 0.98 | 50 | 0 | 47.02 | 0 | Send to Treasury | 150 | 50 | 0 | 50 | 50 | 1.79 | 2 | 47.02 | 46.21 | 0 | 0 | Mismatch: Gateway share rounding \| Order gateway at system rate 2.95 but shares 0.98 x 3 = 2.94 - leftover 0.01 not carried by any row (rounding rule) \| Gateway: displayed 0.98, doc formula 1.79 |
| 13 | TC-021 | NHP-3GEI-692129 | 18230 | 13385 | 100 | 100 | 0 | 100 | 0 | 0 | -4 | 0 | -4 | No Action | 0 | 100 | 0 | 100 | 0 | 0 | 4 | 0 | 0 | -4 | 0 | Mismatch: Ledger Issued payout -4 vs 0 \| -4 shown on both order row and ledger Issued row |
| 14 | TC-022 | NHP-3GEI-575100 | 18232 | 13381 | 100 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | No Action (Comp Voucher Issued) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | Correct per formulas |
| 15 | TC-023 | NHP-3GEI-995580 | 18233 | - | - | 0 | 0 | 0 | 0 | 0 | 0 | - | - | Order row only, status Pending | 0 | - | - | - | - | - | - | - | - | - | - | Mismatch: doc expects status Rejected and no payout rows; system keeps Pending and creates a zero row |
| 16 | TC-025 | NHP-3GEI-021537 | 18221 | 13367 | 100 | 90 | 0 | 90 | 1.81 | 90 | 0 | 84.59 | 0 | Send to Treasury | 90 | 90 | 0 | 90 | 90 | 3.25 | 3.6 | 84.59 | 83.15 | 0 | 0 | Correct per formulas \| Gateway: displayed 1.81, doc formula 3.25 |
| 17 | TC-026 | NHP-3GEI-649610 | 18234 | 13382 | 100 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | No Action (Comp Voucher Issued) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | Correct per formulas |
| 18 | TC-026 | NHP-3GEI-649610 | 18235 | 13383 | 100 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | No Action (Comp Voucher Issued) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | Correct per formulas |
| 19 | TC-030 | NHP-3GEI-108522 | 18224 | 13376 | 100 | 100 | 0 | 100 | 2 | 100 | 0 | 94 | 0 | Send to Treasury | 100 | 100 | 0 | 100 | 100 | 3.6 | 4 | 94 | 92.4 | 0 | 0 | Correct per formulas \| Gateway: displayed 2, doc formula 3.6 |
| 20 | TC-033 | NHP-3GEI-232609 | 18225 | 13375 | 100 | 100 | 0 | 100 | 2 | 100 | 0 | 94 | 0 | Send to Treasury | 100 | 100 | 0 | 100 | 100 | 3.6 | 4 | 94 | 92.4 | 0 | 0 | Correct per formulas \| Gateway: displayed 2, doc formula 3.6 |
| 21 | TC-037 | NHP-3GEI-864848 | 18226 | 13372 | 150 | 150 | 0 | 150 | 2.95 | 150 | 0 | 141.05 | 0 | Send to Treasury | 150 | 150 | 0 | 150 | 150 | 5.35 | 6 | 141.05 | 138.65 | 0 | 0 | Correct per formulas \| Gateway: displayed 2.95, doc formula 5.35 |
| 22 | TC-040/041/045 | NHP-3GEI-856391 | 18227 | 13377 | 100 | 100 | 0 | 100 | 1.93 | 100 | 0 | 94.07 | 0 | Send to Treasury | 300 | 100 | 0 | 100 | 100 | 3.53 | 4 | 94.07 | 92.47 | 0 | 0 | Correct per formulas \| Gateway: displayed 1.93, doc formula 3.53 |
| 23 | TC-040/041/045 | NHP-3GEI-856391 | 18228 | 13379 | 100 | 100 | 0 | 100 | 1.93 | 100 | 0 | 94.07 | 0 | Send to Treasury | 300 | 100 | 0 | 100 | 100 | 3.53 | 4 | 94.07 | 92.47 | 0 | 0 | Correct per formulas \| Gateway: displayed 1.93, doc formula 3.53 |
| 24 | TC-040/041/045 | NHP-3GEI-856391 | 18229 | 13380 | 100 | 100 | 0 | 100 | 1.93 | 100 | 0 | 94.07 | 0 | Send to Treasury | 300 | 100 | 0 | 100 | 100 | 3.54 | 4 | 94.07 | 92.46 | 0 | 0 | Mismatch: Gateway share rounding \| Order gateway at system rate 5.80 but shares 1.93 x 3 = 5.79 - leftover 0.01 not carried \| Gateway: displayed 1.93, doc formula 3.54 |
| 25 | TC-042 | NHP-3GEI-372162 | 18231 | 13386 | 100 | 100 | 0 | 100 | 0 | 0 | -4 | 0 | -4 | No Action | 0 | 100 | 0 | 100 | 0 | 0 | 4 | 0 | 0 | -4 | 0 | Mismatch: Ledger Issued payout -4 vs 0 \| -4 shown on both order row and ledger Issued row |
| 26 | TC-043 | NHP-3GEI-938246 | 18236 | 13384 | 100 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | No Action (Comp Voucher Issued) | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | 0 | Correct per formulas |

#### Observations

1. Gateway fee in system = 1.9% + GBP 0.10 per order, split across items by value (sheet expects 3.5% + 0.10). Calculations otherwise use the displayed fee consistently.
2. Payout rows for service-charge vouchers exclude tax on the service charge (TC-016, TC-018): Tax, Item Total, Collected, gateway and treasury all understated.
3. Gateway split per voucher does not carry the leftover penny (TC-020, VCH-1D x3): shares sum 0.01 below the order gateway fee.
4. Promotion discount is deducted twice in Collected by Ryse and treasury (TC-019).
5. Offline order Ryse fee (-4) shows in both Orders tab and Vouchers tab (TC-021) - confirm it is not deducted twice in Payout Summary.
6. Rejected complimentary order remains Pending (TC-023).
7. Multi-price voucher (VCH-S100 with 60/90 min options) not searchable in admin Create Order; option creation shows an error toast although created.
8. Voucher code is masked in admin and the copy button copies the masked text - redemption needs codes from the voucher emails.
9. Complimentary voucher: Preview Voucher Email shows sample data (VOUCHER-2026-8891, expiry 0000-00-00) instead of the real code; copy button on masked code copies masked text.
10. Single-use voucher (VCH-SU100) keeps GBP 40 balance active after a GBP 60 redemption.
11. Pay with voucher: voucher amount is deducted from Item Base Price and again from Collected by Ryse; Ryse fee charged on the reduced base; no Redeemed row is written for a voucher used together with card/offline payment (TC-049/050/052/053/054); Ryse fee not charged when an order is fully paid by voucher (TC-051, TC-058).
12. Admin voucher payment: amount cannot be lowered when the voucher covers the whole order; on TC-053 panel showed GBP 65 used but GBP 100 was taken; the voucher is redeemed immediately even while the card part is Pending Payment (TC-057).
13. Delivery charge is set per product (Products > Delivery > shipping provider + charge). FEDEX EXPRESS GBP 10 was set on PRD-01/02/03/05/06 and used for TC-001 to TC-013; it is charged per product line, so an order with 2 or 3 lines pays GBP 20 / GBP 30 delivery (the sheet assumes one GBP 10 delivery per order).
14. Payouts > Orders: the Gateway Fee column shows only the item share of the gateway fee (Item Total / Order total incl. delivery), but Hotel payout deducts the full share incl. the delivery part. E.g. TC-001: column 2.18, deducted 2.40 (121 - 2.40 - 4.00 = 114.60). Recomputing a row from the visible columns does not give the Hotel payout shown.
15. Expiry job writes Expired rows on the voucher's last valid day (end date 17 Dec, rows dated 17 Dec) while the voucher stays ACTIVE and redeemable - a GBP 10 redemption on 13377 paid another 9.41 after the full 100 split (TC-044 / TC-045).
16. Expiry rows (17 Dec 2026): card VCH-1D split 30/70 of face value 100, not of treasury left (94.07 -> doc 28.22 / 65.85). Complimentary vouchers (938246, 575100, 649610) also got Expired - Ryse / Expired - Property rows with 30/70 shares (payout 0); doc says complimentary expiry is a single balance-tracking row with no split.
17. Offline orders: voucher ledger Issued row repeats the Ryse fee as payout (-4.00 / -4.20) on top of the order row -fee (TC-021, TC-064).
18. Admin cannot cancel an unpaid order (no cancel action anywhere in admin for Pending Payment orders).
19. Payouts > Orders: tax on service charge is missing on the payout row (TC-005, TC-007): row tax 10.00 on base 105, order charged 10.50; Item Total / Collected are GBP 0.50 lower than the money taken.
20. Products: a Multiple Price Options product (PRD-04) cannot be added in admin Create Order (search returns no result); adding a variant fails with 'Something went wrong while creating Variant' and the Variant panel lists unrelated 'Test T-shirt' S/ML/L variants.
21. Summary tiles (Order payout, Voucher payout, Net/Hotel payout, Ryse payout) all still show 0 after redemptions on 17 Dec 2026.

#### Voucher redemption - actual (Payouts > Vouchers tab, 17 Dec 2026)

| Row | Test case | Order ID | Redemption ID | Order item ID | Voucher ID | Auth code | Treasury at sale (actual) | Redeemed | Current balance after | Remaining balance | Treasury credit (debit) | Payout to hotel | Outcome | Calc check: treasury x redeemed / base (last = remainder) | Calculation correct? |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 55 | TC-028 | NHP-3GEI-499652 | NHP-3O4A-331708 | 18213 | 13371 | AUTH-868278-7579 | 141.05 | 50 | 100 | 100 | -47.02 | 47.02 | To Property | 47.02 | Yes |
| 56 | TC-029 | NHP-3GEI-499652 | NHP-3O4A-071397 | 18213 | 13371 | AUTH-914202-4409 | 141.05 | 100 | 0 | 0 | -94.03 | 94.03 | To Property | 94.03 | Yes |
| 57 | TC-030 | NHP-3GEI-108522 | NHP-3O4A-039449 | 18224 | 13376 | AUTH-968929-5908 | 94 | 25 | 75 | 75 | -23.5 | 23.5 | To Property | 23.5 | Yes |
| 58 | TC-031 | NHP-3GEI-864848 | - | 18226 | 13372 | - | 141.05 | 0 | 150 | 150 | 0 | 0 | Blocked: 'Amount cannot exceed the available balance of GBP 150.00' | - | Yes |
| 59 | TC-032 | NHP-3GEI-108522 | NHP-3O4A-408652 | 18224 | 13376 | AUTH-001142-6841 | 94 | 75 | 0 | 0 | -70.5 | 70.5 | To Property | 70.5 | Yes |
| 60 | TC-033 | NHP-3GEI-232609 | NHP-3O4A-762461 | 18225 | 13375 | AUTH-146538-8690 | 94 | 60 | 40 | 40 | -56.4 | 56.4 | To Property | 56.4 | No - payout correct but GBP 40 stays active (single use not enforced) |
| 61 | TC-034 | NHP-3GEI-692129 | NHP-3O4A-042948 | 18230 | 13385 | AUTH-221053-2594 | 0 | 100 | 0 | 0 | 0 | 0 | To Property | 0 | Yes |
| 62 | TC-036 | NHP-3GEI-643380 | NHP-3O4A-716127 | 18212 | 13370 | AUTH-245430-5804 | 94 | 100 | 0 | 0 | -94 | 94 | To Property | 94 | Yes |
| 63 | TC-037 | NHP-3GEI-864848 | NHP-3O4A-351386 | 18226 | 13372 | AUTH-077263-3761 | 141.05 | 30 | 120 | 120 | -28.21 | 28.21 | To Property | 28.21 | Yes |
| 64 | TC-037 | NHP-3GEI-864848 | NHP-3O4A-730494 | 18226 | 13372 | AUTH-100503-6569 | 141.05 | 70 | 50 | 50 | -65.82 | 65.82 | To Property | 65.82 | Yes |
| 65 | TC-037 | NHP-3GEI-864848 | NHP-3O4A-071345 | 18226 | 13372 | AUTH-124803-8482 | 141.05 | 50 | 0 | 0 | -47.02 | 47.02 | To Property | 47.02 | Yes |
| 66 | TC-038 | NHP-3GEI-516820 | NHP-3O4A-138246 | 18222 | 13363 | AUTH-264919-7034 | 55.18 | 100 | 0 | 0 | -55.18 | 55.18 | To Property | 55.18 | No - consistent with treasury, but treasury understated at sale (should be 75.18) |

Formulas behind these results:

| Cell | Formula | Result |
|---|---|---|
| N55 | `=ROUND(141.05*50/150,2)` | 47.02 |
| N56 | `=141.05-47.02` | 94.03 |
| N57 | `=ROUND(94*25/100,2)` | 23.5 |
| N59 | `=94-23.5` | 70.5 |
| N60 | `=ROUND(94*60/100,2)` | 56.4 |
| N62 | `=ROUND(94*100/100,2)` | 94 |
| N63 | `=ROUND(141.05*30/150,2)` | 28.21 |
| N64 | `=ROUND(141.05*70/150,2)` | 65.82 |
| N65 | `=141.05-28.21-65.82` | 47.02 |
| N66 | `=55.18` | 55.18 |

#### Pay with voucher - actual (Payouts > Orders + Vouchers tabs, 17 Dec 2026) vs Formula & Test Reference

| Row | Test case | Order ID | Order item ID | Type | Item base price | Tax on item | Item total | Gateway fee | Collected by Ryse | Hotel payout (order row) | New voucher treasury (Vouchers tab) | Voucher used - Redeemed row in Payouts | Doc: Collected | Doc: Gateway (system rate on card part) | Doc: Ryse fee | Doc: payout / treasury (with system gateway) | Formula check result |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 71 | TC-049 | NHP-3O4A-580787 | 18277 | Product | 50 | 10 | 60 | 1.24 | 10 | 6.76 | - | None (M50 balance now 0) | 60 | 1.24 | 4 | 54.76 | Mismatch: Item base 50 vs 100; Item total 60 vs 110; Collected 10 vs 60; Ryse fee 2.00 vs 4.00; payout 6.76 vs 54.76; voucher Redeemed row missing (expected 47.02) |
| 72 | TC-050 | NHP-3O4A-806410 | 18278 | Product | 50 | 10 | 60 | 0 | 0 | -2 | - | None (M50 balance now 0) | 0 | 0 | 4 | -4 | Mismatch: Item base 50 vs 100; Item total 60 vs 110; payout -2 vs -4; voucher Redeemed row missing (expected 47.02) |
| 73 | TC-051 | NHP-3O4A-196816 | 18280 | Product | 100 | 10 | 110 | 0 | 0 | 0 | - | NHP-3GEI-632622 Redeemed 110, payout 119.40, balance 40 | 0 | 0 | 4 | -4 | Mismatch: payout 0 vs -4 (Ryse fee not charged). Redeemed row 119.40 = 110/150 x 162.82 (correct) |
| 74 | TC-052 | NHP-3O4A-446969 | 18283 | Voucher | 4 | 0 | 4 | 0.18 | -92 | 0 | -92.34 | None (SP100 balance now 4) | 4 | 0.18 | 4 | -0.18 | Mismatch: Item base 4 vs 100; Collected -92 vs 4; treasury -92.34 vs -0.18; voucher Redeemed row missing (expected 81.21) |
| 75 | TC-053 | NHP-3O4A-761705 | 18285 | Product | 100 | 10 | 110 | 2.18 | 110 | 103.82 | - | None (SN100 fully REDEEMED although GBP 65 shown) | 60 | 1.19 | 4 | 54.81 | Mismatch: Collected 110 vs 60; gateway 2.18 vs 1.19 (charged on 110, not card part); payout 103.82 vs 54.81; Redeemed row missing |
| 76 | TC-053 | NHP-3O4A-761705 | 18286 | Product | 100 | 10 | 110 | 2.18 | 110 | 103.82 | - |  | 60 | 1.19 | 4 | 54.81 | Mismatch: Collected 110 vs 60; gateway 2.18 vs 1.19 (2 x 2.18 = 4.36 > order fee 2.38 on GBP 120 card); payout 103.82 vs 54.81 |
| 77 | TC-054 | NHP-3O4A-586600 | 18272 | Voucher | 70 | 0 | 70 | 1.43 | 40 | 0 | 35.77 | None (M50 balance now 20) | 70 | 1.43 | 4 | 64.57 | Mismatch: Item base 70 vs 100; Collected 40 vs 70; treasury 35.77 vs 64.57; voucher Redeemed row missing (expected 28.21) |
| 78 | TC-057 | NHP-3O4A-847386 | - | Mixed | - | - | - | - | - | - | - | None yet (S100-60 already REDEEMED) | - | - | - | - | Pending - card payment of GBP 225.50 not yet made; no payout rows |
| 79 | TC-058 | NHP-3O4A-806350 | 18282 | Voucher | 150 | 0 | 150 | 0 | 0 | 0 | 0 | NHP-3GEI-204489 Redeemed 150, payout 155.76, balance 0 | 0 | 0 | 6 | -6 | Mismatch: Ryse fee 6.00 not charged (order payout 0, treasury 0, outcome No Action). Redeemed row 155.76 = full treasury (correct) |

#### Product orders - actual (Payouts > Orders tab, 17 Dec 2026) vs Formula & Test Reference

| Row | Test case | Order ID | Order item ID | Item | Item base price | Tax on item | Total item price | Shipment fee | Tax on shipment | Item total | Gateway fee (column) | Collected by Ryse | Hotel payout | Amount paid by card | Doc: Item Base | Doc: Tax | Doc: Item Gross / Collected | Gateway deducted (system 1.9% + 0.10, share incl. delivery) | Doc: Ryse fee | Doc: Hotel payout (with system gateway) | Formula check result |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 84 | TC-001 / 003 / 006 | NHP-3O4A-283534 | 18302 | PRD-01 | 100 | 10 | 110 | 10 | 1 | 121 | 2.18 | 121 | 114.6 | 121 | 100 | 10 | 121 | 2.4 | 4 | 114.6 | Correct: base, tax, shipment tax, Collected and payout match the doc (114.60 = 121 - 2.40 - 4.00). Display issue: Gateway Fee column 2.18 = item share only; 2.40 is deducted. |
| 85 | TC-005 | NHP-3O4A-811824 | 18304 | PRD-05 line 1 | 105 | 10 | 115 | 10 | 1 | 126 | 2.23 | 126 | 119.35 | 253 (order) | 105 | 10.5 | 126.5 | 2.45 | 4.2 | 119.85 | Mismatch: Tax 10 vs 10.50 (tax on SC missing); Item total / Collected 126 vs 126.50; payout 119.35 vs 119.85. SC per unit (5 each) correct. |
| 86 | TC-005 | NHP-3O4A-811824 | 18305 | PRD-05 line 2 | 105 | 10 | 115 | 10 | 1 | 126 | 2.23 | 126 | 119.35 |  | 105 | 10.5 | 126.5 | 2.46 | 4.2 | 119.84 | Mismatch: same as line 1 (payout 119.35 vs 119.84). |
| 87 | TC-007 | NHP-3O4A-873416 | 18306 | PRD-05 | 105 | 10 | 115 | 10 | 1 | 126 | 2.27 | 126 | 119.31 | 126.5 | 105 | 10.5 | 126.5 | 2.5 | 4.2 | 119.8 | Mismatch: Tax 10 vs 10.50 (tax on SC missing); Collected 126 vs 126.50 paid; payout 119.31 vs 119.80. Ryse fee on base incl. SC (4.20) correct. |
| 88 | TC-009 | NHP-3O4A-633744 | 18307 | PRD-06 (special 90) | 90 | 9 | 99 | 10 | 1 | 110 | 1.97 | 110 | 104.21 | 110 | 90 | 9 | 110 | 2.19 | 3.6 | 104.21 | Correct: base uses special price 90, fee 3.60, payout 104.21. Display issue: Gateway Fee column 1.97 vs 2.19 deducted. |
| 89 | TC-010 / 012 | NHP-3O4A-372951 | 18308 | PRD-01 | 100 | 10 | 110 | 10 | 1 | 121 | 2.15 | 121 | 114.64 | 187 (order) | 100 | 10 | 121 | 2.36 | 4 | 114.64 | Correct: gateway split by value (2.36 + 1.29 = 3.65), payout 114.64. Display issue: column 2.15 vs 2.36 deducted. |
| 90 | TC-010 / 012 | NHP-3O4A-372951 | 18309 | PRD-02 | 50 | 5 | 55 | 10 | 1 | 66 | 1.07 | 66 | 62.71 |  | 50 | 5 | 66 | 1.29 | 2 | 62.71 | Correct: payout 62.71. Display issue: column 1.07 vs 1.29 deducted. |
| 91 | TC-013 | NHP-3O4A-152653 | - | 3 x PRD-03 | - | - | - | - | - | - | - | - | - | 99 (pending) | 20 | 2 | 33 | 0.66 each (1.98) | 0.8 | 31.54 | Pending - card payment not yet made; no payout rows |

#### Order types - actual (Payouts tabs, 17 Dec 2026) vs Formula & Test Reference

| Row | Test case | Order ID | Order item ID | Item | Item base | Tax | Shipment + tax | Item total | Gateway fee | Collected | Hotel payout | Vouchers tab Issued row (treasury / payout / outcome) | Formula check result |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 96 | TC-059 / 091 | NHP-3O4A-734533 | 18342 | PRD-01 | 100 | 10 | 11 | 121 | 0 | 0 | -4 | - | Correct: offline row Collected 0, gateway 0, payout -4.00 |
| 97 | TC-064 | NHP-3O4A-427359 | 18344 | PRD-01 | 100 | 10 | 11 | 121 | 0 | 0 | -4 | - | Correct |
| 98 | TC-064 | NHP-3O4A-427359 | 18345 | VCH-M100 | 100 | 0 | 0 | 100 | 0 | 0 | -4 | 0 / -4 / No Action | Mismatch: ledger Issued row payout -4 vs 0 (fee counted twice) |
| 99 | TC-064 | NHP-3O4A-427359 | 18346 | VCH-S100 60 min | 105 | 10 | 0 | 115 | 0 | 0 | -4.2 | 0 / -4.2 / No Action | Mismatch: tax 10 vs 10.50; ledger Issued row payout -4.20 vs 0 |
| 100 | TC-063 | NHP-3O4A-283534 | 18302 | PRD-01 | 100 | 10 | 11 | 121 | 2.18 | 121 | 114.6 | - | Correct: payout 114.60 = 121 - 2.40 - 4.00 (column shows 2.18 item share) |
| 101 | TC-063 | NHP-3O4A-240540 | 18347 | PRD-01 | 100 | 10 | 11 | 121 | 2.18 | 121 | 114.6 | - | Correct (same as 283534) |
| 102 | TC-063 | NHP-3O4A-530127 | 18349 | PRD-01 | 100 | 10 | 11 | 121 | 2.18 | 121 | 114.6 | - | Correct (same as 283534) |

#### Expiry rows seen on 17 Dec 2026 (input for TC-089 / TC-092; expiry cases TC-040 to TC-046 can now be re-run)

| Row | Order ID | Order item ID | Voucher ID | Sale type | Transaction type | Treasury credit | Base value | Expiry share | Payout | Outcome | Doc expectation | Check |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 107 | NHP-3GEI-856391 | 18229 | 13380 | Card (treasury 94.07) | Expired - Ryse | 30 | 100 | 30 | 30 | Send to Ryse | Ryse share 30% x 94.07 = 28.22 | Mismatch: 30 vs 28.22 |
| 108 | NHP-3GEI-856391 | 18229 | 13380 | Card (treasury 94.07) | Expired - Property | 0 | 100 | 70 | 70 | To Property | Hotel share 94.07 - 28.22 = 65.85 | Mismatch: 70 vs 65.85 |
| 109 | NHP-3GEI-372162 | 18231 | 13386 | Offline | Expired - Ryse | 0 | 100 | 30 | 0 | Send to Ryse | Ryse share 30% x 100 = 30, settled from later hotel payout | Share OK; settlement pending |
| 110 | NHP-3GEI-372162 | 18231 | 13386 | Offline | Expired - Property | 0 | 100 | 70 | 0 | To Property | No hotel money (paid offline) | OK |
| 111 | NHP-3GEI-938246 | 18236 | 13384 | Complimentary | Expired - Ryse / Property | 0 | 100 | 30 / 70 | 0 | Send to Ryse / To Property | One Expired row, no payout, no split | Mismatch: split rows written |

#### Voucher expiry - actual (Payouts > Vouchers tab, 17 Dec 2026) vs Formula & Test Reference

| Row | Test case | Order ID | Voucher ID | Transaction type | Treasury credit | Base value | Redeemed | Expiry share | Remaining bal. | Payout | Outcome | Doc expected | Formula check result |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 116 | TC-040 | NHP-3GEI-856391 | 13377 | Expired - Ryse | 30 | 100 | 0 | 30 | 0 | 30 | Send to Ryse | 28.22 | Mismatch: 30 vs 28.22 (split on face 100, not treasury 94.07) |
| 117 | TC-040 | NHP-3GEI-856391 | 13377 | Expired - Property | 0 | 100 | 0 | 70 | 0 | 70 | To Property | 65.85 | Mismatch: 70 vs 65.85 |
| 118 | TC-042 | NHP-3GEI-372162 | 13386 | Expired - Ryse | 0 | 100 | 0 | 30 | 0 | 0 | Send to Ryse | 30 | Mismatch: share 30 correct, payout 0 |
| 119 | TC-042 | NHP-3GEI-372162 | 13386 | Expired - Property | 0 | 100 | 0 | 70 | 0 | 0 | To Property | no row | Mismatch: extra row (doc open question 5) |
| 120 | TC-043 | NHP-3GEI-938246 | 13384 | Expired - Ryse | 0 | 100 | 0 | 30 | 0 | 0 | Send to Ryse | single row, no split | Mismatch: split written |
| 121 | TC-043 | NHP-3GEI-938246 | 13384 | Expired - Property | 0 | 100 | 0 | 70 | 0 | 0 | To Property | single row, no split | Mismatch: split written |
| 122 | TC-044 | NHP-3O4A-583296 (redemption) | 13377 | Redeemed | -9.41 | 100 | 10 | 0 | 90 | 9.41 | To Property | refused | Mismatch: expired voucher redeemed and paid again |
| 123 | TC-041 / 048 | NHP-3O4A-075949 (redemption) | 13444 | Redeemed | -23.51 | 100 | 25 | 0 | 75 | 23.51 | To Property | 23.51 | Correct: 25/100 x 94.05; expiry pending |
| 124 | TC-045 | NHP-3O4A-704572 (redemption) | 13443 | Redeemed | -9.41 | 100 | 10 | 0 | 90 | 9.41 | To Property | 9.41 | Correct: 10/100 x 94.05; next-day status pending |
