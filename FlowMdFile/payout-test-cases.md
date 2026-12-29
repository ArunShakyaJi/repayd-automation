# Ryse payout test cases

**137 cases:** 95 from the test workbook, TC-041 (missing from the workbook's list), and 41 new ones.

The rules behind the expected results are in [how-payouts-should-work.md](how-payouts-should-work.md). The original notes, order IDs and developer comments are in [payout-source-files.md](payout-source-files.md).

I have not run any of these cases. Statuses come from the workbook and the 23 December review.

## 1. Read this first

- **Expected amounts are recalculated** from the rules, not copied from the workbook.
- **The 23 December rules are used:** no Ryse fee on the part paid by voucher, and the Ryse fee is returned on refunds. This changes the expected result of 19 cases, marked **Expected result changed**.
- **Amounts use the documented gateway fee, 3.5% + £0.10.** Staging charges 1.9% + £0.10, so its figures will differ. [Section 6](#6-amounts-to-expect-on-staging) has the staging amounts.
- **Q numbers** (Q1 to Q11) are the open decisions in section 12 of the rules document.
- **Delivery is charged once per order**, as in the workbook data, and sits on the first product row. Staging charges it on every line (Q6).

### Status now

| Status | Cases | Meaning |
|---|---|---|
| Pass | 19 | The 23 December review did not dispute it |
| Re-test | 22 | Marked Pass in the workbook, but the review found it wrong, partly wrong or never run |
| Fail | 30 | As in the workbook |
| Pending | 24 + TC-041 | Not run yet |
| New | 41 | 24 test a written rule; 17 are proposed, because the files do not describe the behaviour |

### Test these first

1. **TC-051 and TC-058:** they failed for charging no Ryse fee, which is now the correct result.
2. **TC-049, 050, 052, 053, 054:** the hotel does not receive the treasury of a voucher used to pay.
3. **TC-067 to TC-075:** product refunds write no payout row, and the maximum is not enforced.
4. **TC-040 to TC-045:** vouchers are not expiring, according to the latest notes.
5. **TC-083, 087, 097:** no payout summary was built for the closed week.
6. **TC-085:** the Ryse fee did not move for any of 13 product orders.

### Notes in the wrong rows

In the workbook, the notes of 18 cases describe a different case. Move them before relying on them:

| Notes are in | They describe | Notes are in | They describe | Notes are in | They describe |
|---|---|---|---|---|---|
| TC-004 | TC-062 | TC-040 | TC-084 | TC-042 | TC-085 |
| TC-043 | TC-086 | TC-044 | TC-087 | TC-045 | TC-088 |
| TC-059 | TC-089 | TC-060 | TC-090 | TC-061 | TC-091 |
| TC-062 | TC-092 | TC-063 | TC-094 | TC-064 | TC-095 |
| TC-065 | TC-096 | TC-066 | TC-097 | TC-083 | TC-099 |
| TC-084 | TC-100 | TC-085 | TC-101 | TC-086 | TC-102 |

## 2. Test data

Tax is 10% exclusive in Store A and 20% inclusive in Store B. A 10% service charge is used where it is on.

| Code | What it is |
|---|---|
| PRD-01 / 02 / 03 | Products at £100 / £50 / £20, no service charge |
| PRD-04 | Product with options: S £100, L £120 |
| PRD-05 | £100, 10% service charge on |
| PRD-06 | List price £100, special price £90 |
| PRD-08 | £100, fixed £5 service charge (not available on staging) |
| PRD-B1 | Store B product. Price not given; £120 including tax is assumed |
| VCH-M50 / M100 / M150 | Monetary vouchers, no tax, no service charge |
| VCH-S100 | Service voucher: 60 min £100, 90 min £150; 10% service charge, 10% tax |
| VCH-SN100 | Service voucher £100, service charge off, 10% tax |
| VCH-SP100 | Monetary voucher, face value £100, special price £90 |
| VCH-SU100 | Single-use service voucher £100 (treasury £112.26) |
| VCH-1D | £100 monetary voucher that expires after one day |
| TEST20 | 20% off. Staging does not accept a 6-character code, so TST20 was used |

## 3. Cases from the workbook

### Product – card

#### TC-001: Product, paid by card

- **Data:** Store A · 1 × PRD-01 (£100) · Delivery £10 · Card
- **Steps:**
  1. Place the order on the storefront and pay by card
  2. Admin > Payouts > Orders tab, search the order ID
- **Expected:**
  - Item Base £100.00, tax £10.00, delivery incl. tax £11.00, Item Gross £121.00, collected £121.00, gateway £4.34, Ryse fee £4.00
  - Hotel payout **£112.66**
- **Status:** Pass

### Product – tax

#### TC-002: Inclusive store, delivery (shipping taxed)

- **Data:** Store B · 1 × PRD-B1 · Delivery £12 incl. tax · Card
- **Steps:**
  1. Place the order and pay by card
  2. Admin > Payouts > Orders tab, search the order ID
- **Expected:**
  - Assumes PRD-B1 is listed at £120 including 20% tax. The files do not give its price.
  - Item Base £100.00, tax £20.00, delivery incl. tax £12.00, Item Gross £132.00, collected £132.00, gateway £4.72, Ryse fee £4.00
  - Tax is taken out by dividing by 1.20, not by taking 20% off
  - Hotel payout **£123.28**
- **Status:** Re-test
- **Remark:** Never run: staging has no tax-inclusive store.

#### TC-003: Shipping is taxed in an exclusive store

- **Data:** Store A · 1 × PRD-01 · Delivery £10 · Card
- **Steps:**
  1. Place the order
  2. Admin > Payouts > Orders tab, search the order ID
- **Expected:**
  - Tax on delivery £1.00, included in Item Gross £121.00
  - Hotel payout **£112.66**
- **Status:** Pass

#### TC-004: Checkout tax display follows the store setting

- **Data:** Store A (exclusive 10%) · 1 × PRD-01 · Delivery £10 | Store B (inclusive 20%) · 1 × PRD-B1 · Delivery £12
- **Steps:**
  1. Add PRD-01 to the Store A cart and go to checkout
  2. Check the price, tax and shipping lines
  3. Repeat in Store B with PRD-B1
- **Expected:**
  - Store A shows £100.00 + tax £10.00 + delivery £11.00 = £121.00
  - Store B shows tax-inclusive prices, with nothing added at the end
  - Payment total equals the checkout total
- **Status:** Re-test
- **Remark:** Store B half never run. The notes in this row are for TC-062.

### Product – service charge

#### TC-005: Service charge per unit at quantity 2

- **Data:** Store A · 2 × PRD-05 · Delivery £10 · Card
- **Steps:**
  1. Place the order
  2. Admin > Payouts > Orders tab, search the order ID
- **Expected:**
  - Service charge applied to each unit, and taxed
  - Row 1: Item Base £110.00, tax £11.00, delivery incl. tax £11.00, Item Gross £132.00, collected £132.00, gateway £4.67, Ryse fee £4.40
  - Row 2: Item Base £110.00, tax £11.00, delivery incl. tax £0.00, Item Gross £121.00, collected £121.00, gateway £4.29, Ryse fee £4.40
  - Order total £253.00, gateway £8.96
  - Hotel payout **£122.93 / £112.31** (delivery on row 1)
- **Status:** Fail
- **Remark:** Tax on the service charge was missing on the payout row.

#### TC-006: No service charge on a product that has it off (admin order)

- **Data:** Store A · Admin standard order · 1 × PRD-01 (SC off) · Delivery £10 · Payment link
- **Steps:**
  1. Create the admin order
  2. Pay via the link
  3. Admin > Payouts > Orders tab, search the order ID
- **Expected:**
  - Service charge £0.00
  - Item Base £100.00, tax £10.00, delivery incl. tax £11.00, Item Gross £121.00, collected £121.00, gateway £4.34, Ryse fee £4.00
  - Hotel payout **£112.66**
- **Status:** Pass

#### TC-007: Product with service charge % switched on (default off)

- **Data:** Store A · 1 × PRD-05 (£100, SC 10% switched on by admin) · Delivery £10 · Card
- **Steps:**
  1. Check the SC toggle is on for PRD-05
  2. Place the order and pay by card
  3. Admin > Payouts > Orders tab, search the order ID
- **Expected:**
  - Service charge £10.00, taxed
  - Item Base £110.00, tax £11.00, delivery incl. tax £11.00, Item Gross £132.00, collected £132.00, gateway £4.72, Ryse fee £4.40
  - Hotel payout **£122.88**
- **Status:** Fail
- **Remark:** Tax on the service charge was missing on the payout row.

#### TC-008: Product with a fixed service charge

- **Data:** Store A · 1 × PRD-08 (£100, fixed SC £5) · Delivery £10 · Card
- **Steps:**
  1. Place the order and pay by card
  2. Admin > Payouts > Orders tab, search the order ID
- **Expected:**
  - Item Base £105.00, tax £10.50, delivery incl. tax £11.00, Item Gross £126.50, collected £126.50, gateway £4.53, Ryse fee £4.20
  - Hotel payout **£117.77**
  - Staging has no fixed service charge setting. Run only if it is added
- **Status:** Re-test
- **Remark:** Never run: the feature does not exist.

### Product – discounts

#### TC-009: Special price on a product

- **Data:** Store A · 1 × PRD-06 (list £100, special £90) · Delivery £10 · Card
- **Steps:**
  1. Place the order
  2. Admin > Payouts > Orders tab, search the order ID
- **Expected:**
  - All figures use £90, not £100
  - Item Base £90.00, tax £9.00, delivery incl. tax £11.00, Item Gross £110.00, collected £110.00, gateway £3.95, Ryse fee £3.60
  - Hotel payout **£102.45**
- **Status:** Pass

### Product – multi-item & quantity

#### TC-010: Two products in one order: fee split by value

- **Data:** Store A · 1 × PRD-01 (£100) + 1 × PRD-02 (£50) · Delivery £10 · Card
- **Steps:**
  1. Place the order
  2. Admin > Payouts > Orders tab, search the order ID
- **Expected:**
  - Row 1: Item Base £100.00, tax £10.00, delivery incl. tax £11.00, Item Gross £121.00, collected £121.00, gateway £4.30, Ryse fee £4.00
  - Row 2: Item Base £50.00, tax £5.00, delivery incl. tax £0.00, Item Gross £55.00, collected £55.00, gateway £1.96, Ryse fee £2.00
  - Hotel payout **£112.70 / £51.04** (delivery on row 1)
  - The two gateway shares add up to £6.26
- **Status:** Pass

#### TC-011: Two variants with different prices

- **Data:** Store A · 1 × PRD-04 S (£100) + 1 × PRD-04 L (£120) · Delivery £10 · Card
- **Steps:**
  1. Place the order
  2. Admin > Payouts > Orders tab, search the order ID
- **Expected:**
  - Row 1: Item Base £100.00, tax £10.00, delivery incl. tax £11.00, Item Gross £121.00, collected £121.00, gateway £4.29, Ryse fee £4.00
  - Row 2: Item Base £120.00, tax £12.00, delivery incl. tax £0.00, Item Gross £132.00, collected £132.00, gateway £4.67, Ryse fee £4.80
  - Hotel payout **£112.71 / £122.53** (delivery on row 1)
- **Status:** Pending
- **Remark:** Product options cannot be ordered in admin.

#### TC-012: Multi-item order with delivery

- **Data:** Store A · 1 × PRD-01 + 1 × PRD-02 · Delivery £10 · Card
- **Steps:**
  1. Place the order
  2. Admin > Payouts > Orders tab, search the order ID
- **Expected:**
  - Same order and figures as TC-010
  - Hotel payout **£112.70 / £51.04**
  - Tax on delivery is included and the rows add up to the £176.00 order
- **Status:** Pass

#### TC-013: Leftover penny – 3 equal items

- **Data:** Store A · 3 × PRD-03 (£20) · Delivery £10 · Card
- **Steps:**
  1. Place the order and pay by card
  2. Admin > Payouts > Orders tab, search the order ID
  3. Add up Collected, Gateway fee and Hotel payout across the 3 rows and compare with the order totals
- **Expected:**
  - Row 1: Item Base £20.00, tax £2.00, delivery incl. tax £11.00, Item Gross £33.00, collected £33.00, gateway £1.20, Ryse fee £0.80
  - Row 2: Item Base £20.00, tax £2.00, delivery incl. tax £0.00, Item Gross £22.00, collected £22.00, gateway £0.80, Ryse fee £0.80
  - Row 3: Item Base £20.00, tax £2.00, delivery incl. tax £0.00, Item Gross £22.00, collected £22.00, gateway £0.80, Ryse fee £0.80
  - Hotel payout **£31.00 / £20.40 / £20.40**
  - Rows add up to the order: collected £77.00, gateway £2.80
  - This data divides exactly, so no penny is left over. Use NEW-06 to test the penny
- **Status:** Pending
- **Remark:** Payment was not completed.

### Voucher – sale

#### TC-014: Monetary voucher, no tax, no SC (£150), card

- **Data:** Store A · 1 × VCH-M150 · Card
- **Steps:**
  1. Buy on the storefront
  2. Admin > Payouts > Orders tab, search the order ID
  3. Admin > Payouts > Vouchers tab, search the order ID
- **Expected:**
  - Tax £0.00
  - Item Base £150.00, tax £0.00, delivery incl. tax £0.00, Item Gross £150.00, collected £150.00, gateway £5.35, Ryse fee £6.00
  - Treasury **£138.65**, hotel payout £0.00, face value £150.00
  - Issued row: payout £0.00
- **Status:** Pass

#### TC-015: Monetary voucher (£100) by payment link

- **Data:** Store A · Admin standard order · 1 × VCH-M100 · Card via emailed link
- **Steps:**
  1. Create the order and send the link
  2. Pay the full amount by card
  3. Admin > Payouts > Orders tab, search the order ID
  4. Admin > Payouts > Vouchers tab, search the order ID
- **Expected:**
  - Item Base £100.00, tax £0.00, delivery incl. tax £0.00, Item Gross £100.00, collected £100.00, gateway £3.60, Ryse fee £4.00
  - Treasury **£92.40**, hotel payout £0.00, face value £100.00
- **Status:** Pass

#### TC-016: Service voucher with service charge

- **Data:** Store A · 1 × VCH-S100 60 min (£100, SC 10%, tax 10%) · Card
- **Steps:**
  1. Buy by card
  2. Admin > Payouts > Orders tab, search the order ID
  3. Admin > Payouts > Vouchers tab, search the order ID
- **Expected:**
  - Service charge £10.00, taxed
  - Item Base £110.00, tax £11.00, delivery incl. tax £0.00, Item Gross £121.00, collected £121.00, gateway £4.34, Ryse fee £4.40
  - Treasury **£112.26**, hotel payout £0.00, face value £100.00
- **Status:** Pass

#### TC-017: Service voucher without service charge

- **Data:** Store A · 1 × VCH-SN100 (£100, SC off, tax 10%) · Card
- **Steps:**
  1. Buy by card
  2. Admin > Payouts > Orders tab, search the order ID
  3. Admin > Payouts > Vouchers tab, search the order ID
- **Expected:**
  - Item Base £100.00, tax £10.00, delivery incl. tax £0.00, Item Gross £110.00, collected £110.00, gateway £3.95, Ryse fee £4.00
  - Treasury **£102.05**, hotel payout £0.00, face value £100.00
- **Status:** Pass

#### TC-018: Voucher variant with a different price

- **Data:** Store A · 1 × VCH-S100 90 min (£150, SC 10%, tax 10%) · Card
- **Steps:**
  1. Buy by card
  2. Admin > Payouts > Orders tab, search the order ID
  3. Admin > Payouts > Vouchers tab, search the order ID
- **Expected:**
  - Figures use the £150 option
  - Item Base £165.00, tax £16.50, delivery incl. tax £0.00, Item Gross £181.50, collected £181.50, gateway £6.45, Ryse fee £6.60
  - Treasury **£168.45**, hotel payout £0.00, face value £150.00
- **Status:** Re-test
- **Remark:** Tax is fixed, but no price option was used.

#### TC-019: Voucher bought with promo code keeps full face value

- **Data:** Store A · 1 × VCH-M100 · Promo TEST20 · Card
- **Steps:**
  1. Apply TEST20 and pay
  2. Admin > Payouts > Orders tab, search the order ID
  3. Admin > Payouts > Vouchers tab, search the order ID
- **Expected:**
  - Discount £20.00 taken once: collected £80.00
  - Item Base £80.00, tax £0.00, delivery incl. tax £0.00, Item Gross £80.00, collected £80.00, gateway £2.90, Ryse fee £3.20
  - Treasury **£73.90**, hotel payout £0.00, face value £100.00
- **Status:** Fail
- **Remark:** Discount taken twice. Later marked Fixed; the same fault is called recurring in TC-038.

#### TC-020: Quantity 3: one voucher and treasury each

- **Data:** Store A · 3 × VCH-M50 in one order (£150) · Card
- **Steps:**
  1. Buy by card
  2. Admin > Payouts > Vouchers tab, search the order ID
- **Expected:**
  - Three vouchers, three ledger rows
  - Row 1: Item Base £50.00, tax £0.00, delivery incl. tax £0.00, Item Gross £50.00, collected £50.00, gateway £1.78, Ryse fee £2.00
  - Row 2: Item Base £50.00, tax £0.00, delivery incl. tax £0.00, Item Gross £50.00, collected £50.00, gateway £1.78, Ryse fee £2.00
  - Row 3: Item Base £50.00, tax £0.00, delivery incl. tax £0.00, Item Gross £50.00, collected £50.00, gateway £1.79, Ryse fee £2.00
  - Treasury **£46.22 / £46.22 / £46.21**, adding up to £138.65
  - Gateway shares add up to £5.35
- **Status:** Re-test
- **Remark:** Gateway shares add up to £2.94, not £2.95.

#### TC-021: Voucher paid offline

- **Data:** Store A · Admin offline order · 1 × VCH-M100 · Bank reference entered, finance approves
- **Steps:**
  1. Create the offline order
  2. Enter bank reference and approve
  3. Admin > Payouts > Orders tab, search the order ID
  4. Admin > Payouts > Vouchers tab, search the order ID
- **Expected:**
  - Collected £0.00, gateway £0.00, treasury £0.00
  - Order row: hotel payout **−£4.00**
  - Issued row: payout **£0.00**. The fee must appear once only
  - Ryse Payout £4.00
- **Status:** Re-test
- **Remark:** −£4.00 shows on both the order row and the Issued row.

#### TC-022: Complimentary voucher approved

- **Data:** Store A · Complimentary order · 1 × VCH-M100 · Reviewer note entered
- **Steps:**
  1. Create the order with a note
  2. Approve as staff
  3. Admin > Payouts > Vouchers tab, search the order ID
- **Expected:**
  - Ledger row Comp Voucher Issued, face value £100.00
  - Tax, Ryse fee, treasury (0, not empty) and payout all £0.00
- **Status:** Re-test
- **Remark:** Treasury is empty instead of 0, and the order header shows a £4.00 Ryse fee.

#### TC-023: Complimentary order rejected

- **Data:** Store A · Complimentary order · 1 × VCH-M100
- **Steps:**
  1. Reject as staff
  2. Admin > Payouts > Orders tab, search the order ID
- **Expected:**
  - Status Rejected
  - No payout rows and no voucher
- **Status:** Re-test
- **Remark:** A payout row is still created, with £9 tax. Status is Cancelled, not Rejected.

#### TC-025: Voucher sold at a special price

- **Data:** Store A · 1 × VCH-SP100 (face value £100, special price £90) · Card
- **Steps:**
  1. Buy by card
  2. Admin > Payouts > Orders tab, search the order ID
  3. Admin > Payouts > Vouchers tab, search the order ID
- **Expected:**
  - Item Base £90.00, tax £0.00, delivery incl. tax £0.00, Item Gross £90.00, collected £90.00, gateway £3.25, Ryse fee £3.60
  - Treasury **£83.15**, hotel payout £0.00, face value £100.00
- **Status:** Pass

#### TC-026: Complimentary order with 2 vouchers

- **Data:** Store A · Complimentary order · 2 × VCH-M100 · Reviewer note entered
- **Steps:**
  1. Create the order with a note
  2. Approve as staff
  3. Admin > Payouts > Vouchers tab, search the order ID
- **Expected:**
  - Two Comp Voucher Issued rows, face value £100.00 each
  - Fee, treasury (0, not empty) and payout all £0.00
- **Status:** Re-test
- **Remark:** Treasury is empty instead of 0, and the order header shows an £8.00 Ryse fee.

#### TC-027: Complimentary order cannot include a product

- **Data:** Store A · Complimentary order
- **Steps:**
  1. Try to add PRD-01 to the order
- **Expected:**
  - The product cannot be added
- **Status:** Pass

### Voucher – redemption

#### TC-028: Partial redemption

- **Data:** VCH-M150 bought by card (treasury £138.65)
- **Steps:**
  1. Redeem £50
  2. Admin > Payouts > Vouchers tab, search the order ID
- **Expected:**
  - Payout **£46.22**
  - Treasury left £92.43, balance £100.00, status Active
- **Status:** Pass

#### TC-029: Second redemption empties the balance

- **Data:** Same voucher after £50 redeemed
- **Steps:**
  1. Redeem £100
  2. Admin > Payouts > Vouchers tab, search the order ID
- **Expected:**
  - Payout **£92.43** (all that is left)
  - Treasury £0.00 exactly, balance shown £0.00, status Redeemed
- **Status:** Re-test
- **Remark:** Payout is right, but the row shows £50 left instead of £0. Treasury ends at −0.0000025.

#### TC-030: Redemption on a £100 monetary voucher

- **Data:** VCH-M100 by card (treasury £92.40)
- **Steps:**
  1. Redeem £25
  2. Admin > Payouts > Vouchers tab, search the order ID
- **Expected:**
  - Payout **£23.10**
  - Treasury left £69.30, balance £75.00
- **Status:** Pass

#### TC-031: Over-redemption refused

- **Data:** VCH-M150, balance £150
- **Steps:**
  1. Try to redeem £160
- **Expected:**
  - Refused. No row; balance stays £150.00
- **Status:** Pass

#### TC-032: Redeem exactly the balance

- **Data:** Voucher with balance £75
- **Steps:**
  1. Redeem £75.00
  2. Try to redeem £0.01
- **Expected:**
  - £75.00 pays **£69.30** (voucher from TC-030)
  - Balance shown £0.00, treasury £0.00
  - £0.01 is refused
- **Status:** Re-test
- **Remark:** Payout is right, but the row shows £25 left instead of £0.

#### TC-033: Single-use voucher must be redeemed in full

- **Data:** VCH-SU100 by card (treasury £112.26)
- **Steps:**
  1. Try to redeem £40
  2. Redeem £100
- **Expected:**
  - £40 is refused; balance stays £100.00
  - £100 pays **£112.26**
- **Status:** Re-test
- **Remark:** It was redeemed in two parts, £60 then £40.

#### TC-034: Offline voucher redemption pays nothing

- **Data:** VCH-M100 sold offline
- **Steps:**
  1. Redeem £40
  2. Admin > Payouts > Vouchers tab, search the order ID
- **Expected:**
  - Payout **£0.00**, treasury £0.00, balance £60.00
- **Status:** Pass

#### TC-035: Complimentary voucher redemption pays nothing

- **Data:** Complimentary VCH-M100
- **Steps:**
  1. Redeem £100
  2. Admin > Payouts > Vouchers tab, search the order ID
- **Expected:**
  - Payout **£0.00**, balance £0.00, status Redeemed
- **Status:** Fail
- **Remark:** The voucher code could not be read. Later notes disagree on whether this is fixed.

#### TC-036: Full redemption in one go

- **Data:** VCH-M100 bought by card (treasury £92.40)
- **Steps:**
  1. Redeem £100
  2. Admin > Payouts > Vouchers tab, search the order ID
- **Expected:**
  - Payout **£92.40**
  - Treasury £0.00, balance £0.00, status Redeemed
- **Status:** Pass

#### TC-037: Three partial redemptions

- **Data:** VCH-M150 bought by card (treasury £138.65)
- **Steps:**
  1. Redeem £50
  2. Redeem £50
  3. Redeem £50
  4. Admin > Payouts > Vouchers tab, search the order ID after each redemption
- **Expected:**
  - Payouts **£46.22 / £46.22 / £46.21**, adding up to £138.65
  - Balance shown £100.00, £50.00, £0.00
  - The last payout takes the leftover penny
- **Status:** Re-test
- **Remark:** Payouts are right, but balances show 120 / 80 / 100 instead of 120 / 50 / 0.

#### TC-038: Discount-price voucher redeemed at face value

- **Data:** VCH-M100 bought with promo TEST20 for £80 (treasury £73.90)
- **Steps:**
  1. Redeem £100
  2. Admin > Payouts > Vouchers tab, search the order ID
- **Expected:**
  - Payout **£73.90** (all the treasury), not £80 or £100
- **Status:** Fail
- **Remark:** Paid £55.18. Later marked "Recurring issue".

### Voucher – expiry

#### TC-040: Unused voucher expires (70/30)

- **Data:** VCH-1D bought by card (treasury £92.40); end date passed
- **Steps:**
  1. Let the daily expiry job run
  2. Admin > Payouts > Vouchers tab, search the order ID
- **Expected:**
  - Hotel 70% **£64.68**, Ryse 30% **£27.72**
  - Split on treasury left, not on face value
  - Treasury £0.00, status Expired. No money moves in Repayd
- **Status:** Fail
- **Remark:** Split was 30 / 70 of face value. A developer note says fixed; the latest note says vouchers are not expiring.

#### TC-041: Partly redeemed voucher expires

- **Data:** VCH-1D bought by card (treasury £92.40) · £25 redeemed; end date passed
- **Steps:**
  1. Let the daily expiry job run
  2. Admin > Payouts > Vouchers tab, search the order ID
- **Expected:**
  - £25 redeemed pays £23.10, leaving treasury £69.30
  - At expiry: hotel **£48.51**, Ryse **£20.79**
  - Treasury £0.00, status Expired
- **Status:** Pending
- **Remark:** Missing from the case list, but the Actual Payout sheet has a row for it. Data and steps are mine, based on that row.

#### TC-042: Offline voucher expires unused

- **Data:** VCH-1D sold offline; end date passed
- **Steps:**
  1. Let the expiry job run
  2. Admin > Payouts > Vouchers tab, search the order ID
- **Expected:**
  - Ryse share **£30.00** (30% × £100 unused), payment mode Offline
  - Not taken now; settled from a later hotel payout
  - Whether a 70% hotel row is written is open (Q7). Its payout must be £0.00 in any case
- **Status:** Fail
- **Remark:** Two rows written, both with payout £0.00. The latest note says vouchers are not expiring.

#### TC-043: Complimentary voucher expires

- **Data:** Complimentary VCH-1D
- **Steps:**
  1. Let the expiry job run
- **Expected:**
  - One Expired row, no 70/30 split, payout £0.00
- **Status:** Fail
- **Remark:** The 70/30 split was written. The latest note says vouchers are not expiring.

#### TC-044: Expired voucher cannot be redeemed

- **Data:** Expired VCH-1D
- **Steps:**
  1. Try to redeem £10
- **Expected:**
  - Refused. No row and no payout
- **Status:** Fail
- **Remark:** £10 was accepted and paid after the expiry rows were written.

#### TC-045: Voucher active on its last valid day

- **Data:** VCH-1D bought today
- **Steps:**
  1. Redeem £10 today
  2. Check status the next day
- **Expected:**
  - Today: £10 pays £9.24, status Active
  - No Expired rows until the last valid day is over
  - Next day: status Expired
- **Status:** Fail
- **Remark:** Expired rows were written on the last valid day.

### Voucher – reinstatement

#### TC-047: Reinstate a fully expired voucher

- **Data:** VCH-1D bought by card, expired unused in week 1; now week 2
- **Steps:**
  1. Reinstate the voucher
  2. Admin > Payouts > Vouchers tab, search the order ID
  3. Open the week 1 and week 2 Payout Summaries
- **Expected:**
  - New rows in week 2: hotel **−£64.68**, Ryse **−£27.72**
  - Week 1 is unchanged. Treasury is back to £92.40, balance £100.00, status Active
  - £27.72 moves from the Ryse channel back to pay-in
- **Status:** Pending

#### TC-048: Reinstate a partly expired voucher, then redeem the rest

- **Data:** VCH-1D bought by card · £25 redeemed · then expired
- **Steps:**
  1. Reinstate the voucher
  2. Redeem the remaining £75
  3. Admin > Payouts > Vouchers tab, search the order ID
- **Expected:**
  - Reversal rows: hotel −£48.51, Ryse −£20.79. Treasury back to £69.30
  - £75 pays **£69.30**
  - Treasury £0.00, balance £0.00, status Redeemed
- **Status:** Pending

### Pay with voucher

#### TC-049: Product paid £50 by voucher + £71 by card

- **Data:** Store A · 1 × PRD-01 · Delivery £10 (total £121) · VCH-M50 bought alone by card (treasury £46.15)
- **Steps:**
  1. Apply the voucher for £50
  2. Pay £71 by card
  3. Admin > Payouts > Orders tab, search the order ID
  4. Admin > Payouts > Vouchers tab, search the order ID
- **Expected:**
  - Item Base £100.00, tax £10.00, delivery incl. tax £11.00, Item Gross £121.00, collected £71.00, gateway £2.59, Ryse fee £2.35
  - Hotel payout **£66.06**
  - Voucher used: Redeemed row pays **£46.15**
- **Status:** Fail · **Expected result changed**
- **Remark:** Voucher amount deducted twice, and no Redeemed row. The expected fee has also changed.

#### TC-050: Product paid £50 by voucher + £71 offline

- **Data:** Store A · Admin order · 1 × PRD-01 · Delivery £10 (total £121) · VCH-M50 (treasury £46.15)
- **Steps:**
  1. Apply voucher £50
  2. Mark £71 offline and approve
  3. Admin > Payouts > Orders tab, search the order ID
- **Expected:**
  - Item Base £100.00, tax £10.00, delivery incl. tax £11.00, Item Gross £121.00, collected £0.00, gateway £0.00, Ryse fee £2.35
  - Hotel payout **−£2.35**
  - Voucher used: Redeemed row pays **£46.15**
  - Ryse Payout £2.35
- **Status:** Re-test · **Expected result changed**
- **Remark:** The voucher used gets no Redeemed row, so the hotel never receives its treasury.

#### TC-051: Product fully paid by voucher

- **Data:** Store A · 1 × PRD-01 · Delivery £10 (total £121) · VCH-M150 (treasury £138.65)
- **Steps:**
  1. Pay all £121 with the voucher
  2. Admin > Payouts > Orders tab, search the order ID
  3. Admin > Payouts > Vouchers tab, search the order ID
- **Expected:**
  - Item Base £100.00, tax £10.00, delivery incl. tax £11.00, Item Gross £121.00, collected £0.00, gateway £0.00, Ryse fee £0.00
  - Hotel payout **£0.00**. No Ryse fee, because it is all paid by voucher
  - Voucher used: Redeemed row pays **£111.84**
- **Status:** Fail · **Expected result changed**
- **Remark:** **May now be a pass.** It failed for charging no Ryse fee, which is now the rule. Re-test.

#### TC-052: Card part too small to cover the Ryse fee

- **Data:** Store A · Buy 1 × VCH-M150 (£150, Ryse fee £6) · Pay £146 with another VCH-M150 (balance £150) + £4 by card
- **Steps:**
  1. Apply the voucher for £146
  2. Pay £4 by card
  3. Admin > Payouts > Orders tab, search the order ID
  4. Admin > Payouts > Vouchers tab, search the order ID
- **Expected:**
  - Item Base £150.00, tax £0.00, delivery incl. tax £0.00, Item Gross £150.00, collected £4.00, gateway £0.24, Ryse fee £0.16
  - New voucher treasury **£3.60**, hotel payout £0.00
  - Voucher used: Redeemed row pays **£134.95**
  - With no fee on the voucher part, £4 does cover the fee, so the case title no longer applies
- **Status:** Fail · **Expected result changed**
- **Remark:** Voucher amount deducted twice, and no Redeemed row. The later columns disagree: "Not Fixed", then "Fixed". The expected fee has also changed.

#### TC-053: Multi-item order paid partly by voucher

- **Data:** Store A · PRD-01 + PRD-02 · Delivery £10 (total £176) · VCH-M100 (treasury £92.40)
- **Steps:**
  1. Pay £65 by voucher and £111 by card
  2. Admin > Payouts > Orders tab, search the order ID
- **Expected:**
  - Row 1: Item Base £100.00, tax £10.00, delivery incl. tax £11.00, Item Gross £121.00, collected £76.31, gateway £2.74, Ryse fee £2.52
  - Row 2: Item Base £50.00, tax £5.00, delivery incl. tax £0.00, Item Gross £55.00, collected £34.69, gateway £1.25, Ryse fee £1.26
  - Hotel payout **£71.05 / £32.18** (delivery on row 1)
  - Voucher used: Redeemed row pays **£60.06**
  - Exactly £65.00 is taken from the voucher; balance £35.00
- **Status:** Fail · **Expected result changed**
- **Remark:** £65 was typed but £100 was taken. The later columns disagree: "Not Fixed", then "Fixed".

#### TC-054: Buy a voucher with another voucher + card

- **Data:** Store A · Buy VCH-M100 · Pay £30 with VCH-M50 (treasury £46.15) + £70 card
- **Steps:**
  1. Apply VCH-M50 for £30
  2. Pay £70 by card
  3. Admin > Payouts > Orders tab, search the order ID
  4. Admin > Payouts > Vouchers tab, search the order ID
- **Expected:**
  - Item Base £100.00, tax £0.00, delivery incl. tax £0.00, Item Gross £100.00, collected £70.00, gateway £2.55, Ryse fee £2.80
  - New voucher treasury **£64.65**, face value £100.00, hotel payout £0.00
  - Voucher used: Redeemed row pays **£27.69**, balance £20.00
- **Status:** Re-test · **Expected result changed**
- **Remark:** Collected shows £40, not £70. The voucher used gets no Redeemed row.

#### TC-055: Voucher code at storefront checkout

- **Data:** Store A · Any product · valid voucher code
- **Steps:**
  1. Apply the code and confirm
- **Expected:**
  - The code is accepted and the discount is shown
  - The order is created and a Redeemed row is written
- **Status:** Re-test
- **Remark:** Never run.

#### TC-056: Voucher on admin payment panel

- **Data:** Store A · Admin order · valid voucher
- **Steps:**
  1. Apply on the payment panel and pay
- **Expected:**
  - The voucher is accepted and the amount typed is the amount used
  - A Redeemed row is written
- **Status:** Re-test
- **Remark:** The amount typed is sometimes ignored, and no Redeemed row is written.

#### TC-057: Mixed basket part-paid with a voucher

- **Data:** Store A · 1 × PRD-01 (delivery, £121) + 1 × VCH-M100 (£100) + 1 × VCH-S100 60 min (£121) = £342 · VCH-M150 (balance £150)
- **Steps:**
  1. Apply VCH-M150 for £150
  2. Pay £192 by card
  3. Admin > Payouts > Orders tab, search the order ID
  4. Admin > Payouts > Vouchers tab, search the order ID
- **Expected:**
  - Row 1: Item Base £100.00, tax £10.00, delivery incl. tax £11.00, Item Gross £121.00, collected £67.93, gateway £2.41, Ryse fee £2.25
  - Row 2: Item Base £100.00, tax £0.00, delivery incl. tax £0.00, Item Gross £100.00, collected £56.14, gateway £1.99, Ryse fee £2.25
  - Row 3: Item Base £110.00, tax £11.00, delivery incl. tax £0.00, Item Gross £121.00, collected £67.93, gateway £2.42, Ryse fee £2.47
  - PRD-01 hotel payout **£63.27**
  - VCH-M100 treasury **£51.90**; VCH-S100 treasury **£63.04**
  - Voucher used: Redeemed row pays **£138.65**
- **Status:** Fail · **Expected result changed**
- **Remark:** The voucher was used up while the card payment was still pending.

#### TC-058: Buy a voucher paid in full with another voucher

- **Data:** Store A · Buy 1 × VCH-M100 · Pay all £100 with a VCH-M150 (balance £150)
- **Steps:**
  1. Apply VCH-M150 for £100
  2. Confirm the order
  3. Admin > Payouts > Orders tab, search the order ID
  4. Admin > Payouts > Vouchers tab, search the order ID
- **Expected:**
  - Item Base £100.00, tax £0.00, delivery incl. tax £0.00, Item Gross £100.00, collected £0.00, gateway £0.00, Ryse fee £0.00
  - New voucher treasury **£0.00**, hotel payout **£0.00**, face value £100.00. No Ryse fee
  - Voucher used: Redeemed row pays **£92.43**
- **Status:** Fail · **Expected result changed**
- **Remark:** **May now be a pass.** It failed for charging no Ryse fee, which is now the rule. Re-test.

### Order types

#### TC-059: Admin offline product order

- **Data:** Store A · Admin offline order · 1 × PRD-01 · Delivery £10
- **Steps:**
  1. Create the order
  2. Enter bank reference and approve
  3. Admin > Payouts > Orders tab, search the order ID
- **Expected:**
  - Item Base £100.00, tax £10.00, delivery incl. tax £11.00, Item Gross £121.00, collected £0.00, gateway £0.00, Ryse fee £4.00
  - Hotel payout **−£4.00**
  - Ryse Payout £4.00
- **Status:** Pass
- **Remark:** The notes in this row are for TC-089, but the Actual Payout sheet supports the pass.

#### TC-060: Failed payment

- **Data:** Store A · 1 × PRD-01 · Declining test card
- **Steps:**
  1. Pay with the declining card
  2. Admin > Payouts > Orders tab, search the order ID
- **Expected:**
  - Order Failed. No payout rows and no voucher or shipment
- **Status:** Fail
- **Remark:** No evidence for a failed payment: the notes in this row are for the refund ledger test (TC-090).

#### TC-061: Cancelled unpaid order

- **Data:** Store A · Admin standard order · 1 × PRD-01
- **Steps:**
  1. Send the payment link
  2. Cancel the order
  3. Open the link
- **Expected:**
  - Status Cancelled, no payout rows
  - The payment link no longer takes payment
- **Status:** Pending
- **Remark:** Admin has no way to cancel an unpaid order. The notes in this row are for TC-091.

#### TC-062: Product item status flow

- **Data:** Store A · 1 × PRD-01 delivery order
- **Steps:**
  1. Mark the order as shipped
  2. Check the item status
- **Expected:**
  - Item status goes from To Be Shipped to Shipped
  - Payout figures do not change
- **Status:** Re-test
- **Remark:** No evidence: the notes in this row are for a settlement test.

#### TC-063: Product order via payment link (admin standard)

- **Data:** Store A · Admin standard order · 1 × PRD-01 · Delivery £10 · Card via emailed link
- **Steps:**
  1. Create the admin order and send the payment link
  2. Pay via the link
  3. Admin > Payouts > Orders tab, search the order ID
- **Expected:**
  - Same as TC-001
  - Hotel payout **£112.66**
- **Status:** Pass
- **Remark:** The notes in this row are for TC-094, but the Actual Payout sheet supports the pass.

#### TC-064: Offline mixed basket (product + vouchers)

- **Data:** Store A · Admin offline order · 1 × PRD-01 (delivery) + 1 × VCH-M100 + 1 × VCH-S100 60 min · bank reference entered
- **Steps:**
  1. Create the offline order
  2. Enter the bank reference and approve
  3. Admin > Payouts > Orders tab, search the order ID
  4. Admin > Payouts > Vouchers tab, search the order ID
- **Expected:**
  - Collected and gateway £0.00 on every row
  - Hotel payout **−£4.00 / −£4.00 / −£4.40** (service charge taxed and included in the base)
  - Voucher treasury £0.00, and Issued rows pay £0.00
  - Ryse Payout £12.40
- **Status:** Fail
- **Remark:** Issued rows repeat the Ryse fee. The notes in this row are for TC-095.

### Ryse fee capture

#### TC-065: Fee deducted vs not deducted, by payment type

- **Data:** Data 1: PRD-01 delivery, card · Data 2: PRD-01 delivery, offline · Data 3: PRD-01 delivery, fully by voucher · Data 4: VCH-M150 bought with £146 voucher + £4 card · Data 5: refund of Data 1
- **Steps:**
  1. Place each order
  2. Check its contribution in Payout Summary
- **Expected:**
  - Data 1: fee £4.00 deducted at capture. Order Payout £112.66, Ryse Payout £0.00
  - Data 2: not deducted. Order Payout £0.00 (−4.00 + 4.00), Ryse Payout £4.00
  - Data 3: no fee. Order Payout £0.00, Ryse Payout £0.00, Voucher Payout £111.84
  - Data 4: fee £0.16 deducted. Ryse Payout £0.00, new treasury £3.60, Voucher Payout £134.95
  - Data 5: Order Payout −£117.00, Ryse Payout £0.00. Where the returned fee is shown is open (Q4)
- **Status:** Pending · **Expected result changed**
- **Remark:** The notes in this row are for TC-096.

#### TC-066: Not-deducted fee is not charged twice

- **Data:** New week with only one offline PRD-01 order
- **Steps:**
  1. Close the week
  2. Open Payout Summary
- **Expected:**
  - Order Payout £0.00, Ryse Payout £4.00, Hotel payout £0.00
  - Nothing can be settled yet, so Ryse £4.00 stays Pending for the next cycle
- **Status:** Fail
- **Remark:** No summary was built, so this could not be checked. The notes in this row are for TC-097.

### Refund – product

#### TC-067: Full Amount refund

- **Data:** PRD-01 with delivery paid by card (payout £112.66)
- **Steps:**
  1. Refund with Full Amount
  2. Admin > Payouts > Orders tab, search the order ID
- **Expected:**
  - Refund £121.00; Ryse fee returned £4.00
  - Refund row **−£117.00**; hotel left with −£4.34, the gateway fee
  - Original row unchanged
- **Status:** Fail · **Expected result changed**
- **Remark:** No refund row was written, and delivery was left out.

#### TC-068: Exclude Shipment refund

- **Data:** PRD-01 with delivery paid by card
- **Steps:**
  1. Refund with Exclude Shipment
  2. Admin > Payouts > Orders tab, search the order ID
- **Expected:**
  - Refund £110.00; Ryse fee returned £4.00 (the whole item price is refunded)
  - Refund row **−£106.00**; hotel left with £6.66
- **Status:** Fail · **Expected result changed**
- **Remark:** No refund row was written.

#### TC-069: Custom refunds and the cumulative maximum

- **Data:** PRD-01 with delivery paid by card (£121)
- **Steps:**
  1. Refund custom £50
  2. Refund custom £80
  3. Refund custom £71
- **Expected:**
  - £50.00 accepted
  - £80.00 refused, because only £71.00 is left
  - £71.00 accepted
  - Together the refund rows are −£121.00 plus £4.00 fee returned. The split of the £4.00 between the two is open (Q3)
- **Status:** Fail · **Expected result changed**
- **Remark:** The total went above the maximum: £130 against £110.

#### TC-070: Refund above the maximum

- **Data:** PRD-01 with delivery paid by card (£121)
- **Steps:**
  1. Refund custom £121.01
- **Expected:**
  - Refused, no row. The maximum is £121.00
- **Status:** Fail
- **Remark:** £121.01 was accepted.

#### TC-071: Refund one item of a multi-item order

- **Data:** PRD-01 + PRD-02 with delivery paid by card
- **Steps:**
  1. Refund PRD-02 Full Amount
  2. Admin > Payouts > Orders tab, search the order ID
- **Expected:**
  - PRD-02: refund £55.00, Ryse fee returned £2.00, refund row **−£53.00**
  - PRD-01 row unchanged at £112.70
- **Status:** Fail · **Expected result changed**
- **Remark:** No refund row was written.

#### TC-072: Refund of an order paid partly by voucher

- **Data:** PRD-01 with delivery paid £50 voucher + £71 card
- **Steps:**
  1. Open the refund
  2. Refund in full
- **Expected:**
  - Maximum offered is £71.00, the card part
  - Ryse fee returned £2.35; refund row **−£68.65**; hotel left with −£2.59
  - The £50 voucher is not reinstated
- **Status:** Fail · **Expected result changed**
- **Remark:** The voucher part was offered for refund.

#### TC-073: Refund of an offline order

- **Data:** PRD-01 offline order (delivery)
- **Steps:**
  1. Open the refund
- **Expected:**
  - No card refund, because the hotel refunds the customer itself
  - Refund row **+£4.00**: the Ryse fee is returned, so the hotel is left with £0.00
- **Status:** Re-test · **Expected result changed**
- **Remark:** The Ryse fee is not returned.

#### TC-074: Refund creates a refund row

- **Data:** Any card product order
- **Steps:**
  1. Refund it
  2. Admin > Payouts > Orders tab, search the order ID
- **Expected:**
  - A new refund row on the refund date, linked to the order
  - The original row is unchanged
- **Status:** Fail · **Expected result changed**
- **Remark:** No refund row was written.

#### TC-075: Refund goes into the refund week

- **Data:** PRD-01 delivery order paid in week 1
- **Steps:**
  1. Refund £121 in week 2
  2. Open both week summaries
- **Expected:**
  - Week 1 keeps £112.66
  - Week 2 gets −£117.00
- **Status:** Fail · **Expected result changed**
- **Remark:** No refund row was written.

#### TC-076: Refund excluding the gateway fee

- **Data:** PRD-01 with delivery paid by card (£121)
- **Steps:**
  1. Open the refund
  2. Choose the option that excludes the gateway fee and refund
  3. Admin > Payouts > Orders tab, search the order ID
- **Expected:**
  - Not a documented option, and it is not on the screen. Confirm that it is wanted
  - If added: refund £116.66 (121.00 − 4.34), and the hotel would be left with £0.00
- **Status:** Pending
- **Remark:** The option does not exist.

### Refund – voucher

#### TC-077: Refund an unused monetary voucher

- **Data:** VCH-M150 by card (treasury £138.65)
- **Steps:**
  1. Refund Full Amount
  2. Admin > Payouts > Orders tab, search the order ID
  3. Admin > Payouts > Vouchers tab, search the order ID
- **Expected:**
  - Refund £150.00; treasury reversed £138.65; Ryse fee returned £6.00
  - Refund row **−£5.35**, the gateway fee
  - Voucher Cancelled, treasury £0.00, order status updated
- **Status:** Fail · **Expected result changed**
- **Remark:** Order stayed Confirmed. Marked Fixed, then "Recurring issue". The expected row has changed from −£11.35.

#### TC-078: Refund an unused service voucher

- **Data:** VCH-S100 60 min by card (treasury £112.26)
- **Steps:**
  1. Refund Full Amount
- **Expected:**
  - Refund £121.00; treasury reversed £112.26; Ryse fee returned £4.40
  - Refund row **−£4.34**, the gateway fee
  - Voucher Cancelled
- **Status:** Fail · **Expected result changed**
- **Remark:** Same as TC-077. The expected row has also changed.

#### TC-079: Partly redeemed voucher cannot be refunded

- **Data:** VCH-M150 with £50 redeemed
- **Steps:**
  1. Try to refund
- **Expected:**
  - Refused. No refund row; the voucher is unchanged
- **Status:** Fail
- **Remark:** Marked "Not Fixed".

#### TC-080: Expired voucher cannot be refunded

- **Data:** Expired VCH-1D
- **Steps:**
  1. Try to refund
- **Expected:**
  - Refused. No refund row
- **Status:** Re-test
- **Remark:** The attempt was not recorded.

#### TC-081: Cancelled voucher cannot be redeemed

- **Data:** Refunded VCH-M150
- **Steps:**
  1. Try to redeem £10
- **Expected:**
  - Refused. No Redeemed row
- **Status:** Re-test
- **Remark:** The attempt was not recorded.

### Payout summary & settlement

#### TC-083: Payout summary for one week (every kind of row)

- **Data:** New week, Store A: PRD-01 delivery by card · PRD-01 offline · VCH-M150 by card · refund of an earlier PRD-01 delivery order · VCH-1D (treasury £92.40) expires unused
- **Steps:**
  1. Create all five events in the same week
  2. Close the week
  3. Open Payout Summary and check Order, Voucher, Ryse and Hotel payout
- **Expected:**
  - Order Payout **−£4.34** (112.66 + 0.00 + 0.00 − 117.00)
  - Voucher Payout **£64.68**; Ryse Payout **£31.72** (4.00 + 27.72)
  - Hotel payout **£60.34**
  - In the cycle: £88.06 available, Ryse settled £31.72, hotel paid **£56.34**. Assumes the returned £4.00 is back in pay-in (Q4)
- **Status:** Pending
- **Remark:** The notes in this row are for TC-099.

#### TC-084: Card capture lands in hotel pay-in with two fee debits

- **Data:** Store A · 1 × PRD-01 · Delivery £10 · Card
- **Steps:**
  1. Place the order
  2. Open the Repayd pay-in ledger for Store A
  3. Check the capture, the gateway fee debit and the Ryse fee debit
- **Expected:**
  - Pay-in receives £121.00
  - Two debits: gateway £4.34 and Ryse fee £4.00
  - £112.66 stays in pay-in
- **Status:** Pending
- **Remark:** The notes in this row are for TC-100.

#### TC-085: Ryse fee moved to the Ryse payout channel

- **Data:** Order from the case above
- **Steps:**
  1. Open the Repayd Ryse payout channel
  2. Check the Ryse fee transfer for the order
- **Expected:**
  - £4.00 is moved from pay-in to the Ryse channel straight after capture, for product orders as well as vouchers
- **Status:** Re-test
- **Remark:** The fee moved for 38 voucher orders but none of 13 product orders. The notes in this row are for the CSV test (TC-101).

#### TC-086: Voucher treasury held in pay-in until redemption

- **Data:** Store A · 1 × VCH-M100 by card
- **Steps:**
  1. Buy the voucher
  2. Check the treasury stays in pay-in
  3. Redeem £50
  4. Check the released amount moves at the next sweep
- **Expected:**
  - £92.40 stays in pay-in after the sale
  - After £50 is redeemed, £46.20 is paid in the next cycle and £46.20 stays
- **Status:** Pending
- **Remark:** The notes in this row are for TC-102.

#### TC-087: Sweep pay-in to the hotel payout channel on schedule

- **Data:** Store A · weekly payout · card orders in the week
- **Steps:**
  1. Wait for the week to close
  2. Check the sweep from pay-in to the hotel payout channel
- **Expected:**
  - After the period closes, Ryse is settled first, then the hotel amount moves once
  - Amount equals the summary
- **Status:** Pending

#### TC-088: Hotel payout channel to hotel bank

- **Data:** After the sweep above
- **Steps:**
  1. Check the transfer from the hotel payout channel to the hotel bank account
- **Expected:**
  - Bank transfer equals the amount in the hotel payout channel
  - Reference and date are recorded; status Settled
- **Status:** Pending

#### TC-089: Expiry Ryse share settled in the next payout cycle

- **Data:** VCH-1D bought by card, expired unused
- **Steps:**
  1. Check no money moves at expiry
  2. Run the next payout cycle
  3. Check the Ryse share moves to the Ryse payout channel
- **Expected:**
  - No money moves at expiry
  - Next cycle: £27.72 moves to the Ryse channel, then the Ryse status is Settled
- **Status:** Pending

#### TC-090: Refund debits pay-in; gateway fee stays with the hotel

- **Data:** PRD-01 with delivery paid by card, refunded in full
- **Steps:**
  1. Refund the order
  2. Check the pay-in debit and the hotel payout for the week
- **Expected:**
  - Pay-in is debited £121.00 at once
  - The £4.34 gateway fee is not returned; the £4.00 Ryse fee is
  - The hotel is left with −£4.34 for this order
- **Status:** Pending

#### TC-091: Offline Ryse fee recovered from the next payout

- **Data:** Store A · Admin offline order · 1 × PRD-01 (delivery)
- **Steps:**
  1. Approve the offline order
  2. Run the next payout cycle
  3. Check the Ryse fee is settled from the hotel payout
- **Expected:**
  - £4.00 is settled to Ryse before the hotel is paid
  - The hotel is charged once only
- **Status:** Pending

#### TC-092: Offline voucher expiry share recovered from a later payout

- **Data:** VCH-1D sold offline, expired unused
- **Steps:**
  1. Let the expiry job run
  2. Run the next payout cycle
  3. Check the Ryse share is settled from the hotel payout
- **Expected:**
  - £30.00 is settled to Ryse before the hotel is paid
- **Status:** Pending

#### TC-094: Negative week carried forward

- **Data:** Store A · week 2: only a £70 refund and one offline PRD-01 order · week 3: card orders
- **Steps:**
  1. Close week 2
  2. Close week 3 and run the payout cycle
  3. Check what is settled for week 2 and week 3
- **Expected:**
  - Close of week 2: pay-in −£70.00, Ryse £4.00 stays Pending, the hotel is paid £0.00
  - With £200.00 net from card orders in week 3: Ryse £4.00 is settled, the hotel is paid **£126.00**, and both weeks are Settled
  - This follows the documents' Example 3, which returns no Ryse fee on the £70 refund. If a fee is returned (Q3), the total rises by that amount
- **Status:** Pending

#### TC-095: Below-minimum payout stays pending

- **Data:** Store A · minimum £50 · a week with a small hotel payout (e.g. one PRD-03 order)
- **Steps:**
  1. Close the week and run the payout cycle
  2. Check the hotel status and the next cycle
- **Expected:**
  - PRD-03 with delivery: hotel payout £30.94, below £50.00, so nothing is paid and the status is Pending
  - It is added to the next cycle
- **Status:** Pending

#### TC-096: End-of-cycle reconciliation

- **Data:** Any completed payout cycle
- **Steps:**
  1. Compare pay-in, Ryse channel and hotel bank transfers with the Payout Summary
- **Expected:**
  - Every transfer matches one summary amount, and nothing is left unexplained
  - Closing pay-in = treasury still held + amounts still Pending
- **Status:** Pending

#### TC-097: Payouts tiles equal the sum of rows

- **Data:** Any closed week
- **Steps:**
  1. Export the week's CSV
  2. Add up the rows and compare with each tile
- **Expected:**
  - Each of the four tiles equals the sum of its rows, with the Ryse fee not deducted added back in Order Payout
- **Status:** Pending

### Process checks

#### TC-099: Duplicate payment confirmation creates no duplicate rows

- **Data:** Store A · 1 × PRD-01 · Delivery · Card
- **Steps:**
  1. Place the order
  2. Resend the Repayd payment confirmation (webhook)
  3. Admin > Payouts > Orders tab, search the order ID
- **Expected:**
  - One payout row and one set of transfers
  - Hotel payout stays £112.66
- **Status:** Pending

#### TC-100: Order item payouts hidden from property users

- **Data:** Store A hotel admin login
- **Steps:**
  1. Open Payouts as the hotel admin
  2. Check the columns and rows shown
- **Expected:**
  - Only this hotel's rows are shown, and there is no Ryse Payout column
  - Whether Ryse's expiry rows and status are visible is open (Q11)
- **Status:** Pending

#### TC-101: CSV export totals equal the screen

- **Data:** Any filtered Payouts view
- **Steps:**
  1. Export CSV
  2. Compare rows and totals with the screen
- **Expected:**
  - Same rows, columns, order count and totals as the screen
- **Status:** Pending

#### TC-102: Batch job rerun and week boundary

- **Data:** Store A · one order at 23:59 Sunday and one at 00:01 Monday
- **Steps:**
  1. Place both orders
  2. Run the summary job, then run it again
  3. Check which week each order is in and that no rows are duplicated
- **Expected:**
  - The 23:59 order is in the first week and the 00:01 order in the next
  - A second run adds no rows and changes no totals
- **Status:** Pending

## 4. New cases to add

**Rule** means a written rule that no workbook case tests fully. **Proposed** means the files do not describe the behaviour, so confirm the expected result first.

### New: Product

#### NEW-01: Tax-inclusive product, pickup

- **Type:** Rule
- **Data:** Inclusive 10% store · £99 product · Pickup · Card
- **Steps:**
  1. Place the order
- **Expected:**
  - Item Base £90.00, tax £9.00, not £9.90
  - Gateway £3.57, Ryse fee £3.60
  - Hotel payout **£91.83**

#### NEW-02: Tax-exclusive product, pickup

- **Type:** Rule
- **Data:** Store A · 1 × PRD-01 · Pickup · Card
- **Steps:**
  1. Place the order
- **Expected:**
  - Collected £110.00, gateway £3.95, Ryse fee £4.00
  - Hotel payout **£102.05**

#### NEW-03: Product with a promo code

- **Type:** Rule
- **Data:** Store A · 1 × PRD-01 · 20% promo · Pickup · Card
- **Steps:**
  1. Apply the code and pay
- **Expected:**
  - Item Base £80.00, tax £8.00, collected £88.00, gateway £3.18, Ryse fee £3.20
  - Hotel payout **£81.62**

#### NEW-04: Service charge with a promo code

- **Type:** Rule
- **Data:** Store A · 1 × PRD-05 (SC 10%) · 20% promo · Pickup · Card
- **Steps:**
  1. Apply the code and pay
- **Expected:**
  - Service charge is £10.00, 10% of the £100 price before discount, not £8.00
  - Item Base £90.00, tax £9.00, gateway £3.57, Ryse fee £3.60
  - Hotel payout **£91.83**

#### NEW-05: Quantity 2 of one product

- **Type:** Rule
- **Data:** Store A · 2 × PRD-01 · Pickup · Card
- **Steps:**
  1. Place the order
- **Expected:**
  - Two payout rows, one per unit
  - Gateway £7.80 split £3.90 / £3.90
  - Hotel payout **£102.10 / £102.10**

#### NEW-06: Leftover penny that really occurs

- **Type:** Rule
- **Data:** Store A · 3 × PRD-03 (£20) · Pickup · Card
- **Steps:**
  1. Place the order
  2. Add up the three rows
- **Expected:**
  - Gateway £2.41 split £0.80 / £0.80 / £0.81
  - Hotel payout **£20.40 / £20.40 / £20.39**
  - Rows add up to the order. Which row takes the penny is open (Q5)

#### NEW-07: Gateway Fee column equals the amount deducted

- **Type:** Rule
- **Data:** The TC-001 order
- **Steps:**
  1. Compare the column with collected − Ryse fee − hotel payout
- **Expected:**
  - Column shows £4.34, including the share for delivery

### New: Voucher sale

#### NEW-08: Service voucher with service charge and promo

- **Type:** Rule
- **Data:** Store A · 1 × VCH-S100 60 min · 20% promo · Card
- **Steps:**
  1. Apply the code and pay
- **Expected:**
  - Service charge £10.00, on the price before discount
  - Treasury **£91.83**, face value £100.00

### New: Voucher expiry

#### NEW-09: Offline voucher, partly redeemed, expires

- **Type:** Rule
- **Data:** VCH-M100 sold offline · £40 redeemed · then expired
- **Steps:**
  1. Let the expiry job run
- **Expected:**
  - Ryse share **£18.00** (30% × £60 unused)
  - Settled from a later hotel payout

#### NEW-10: Expiry job run twice

- **Type:** Rule
- **Data:** Any voucher expired by the job
- **Steps:**
  1. Run the job again
- **Expected:**
  - No new rows; the summary is unchanged

#### NEW-11: Exact expiry boundary

- **Type:** Rule
- **Data:** VCH-1D on its last valid day
- **Steps:**
  1. Redeem £10 just before midnight
  2. Redeem £10 just after midnight
- **Expected:**
  - Before midnight: accepted
  - After midnight: refused
  - Which time zone sets midnight is not stated in the files

### New: Reinstatement

#### NEW-12: Reinstated Ryse share is not netted

- **Type:** Rule
- **Data:** Voucher from TC-047
- **Steps:**
  1. Run the week 2 payout cycle
- **Expected:**
  - £27.72 moves from the Ryse channel to pay-in, then the row is Settled
  - It is not taken off the next hotel payout

### New: Redemption

#### NEW-13: Two redemptions at the same moment

- **Type:** Proposed
- **Data:** VCH-M100, balance £100
- **Steps:**
  1. Send two £80 redemptions together
- **Expected:**
  - One is accepted and one refused
  - Balance £20.00; it never goes below £0

### New: Pay with voucher

#### NEW-14: Card part fails after the voucher is applied

- **Type:** Proposed
- **Data:** £121 order · £50 voucher + £71 on a declining card
- **Steps:**
  1. Pay
- **Expected:**
  - Order not confirmed, and no payout rows
  - The £50 is available on the voucher again. The files do not state this rule

#### NEW-15: Expired, cancelled or empty voucher at checkout

- **Type:** Rule
- **Data:** One voucher of each kind
- **Steps:**
  1. Apply each code
- **Expected:**
  - Each is refused with a clear message

#### NEW-16: Two vouchers on one order

- **Type:** Proposed
- **Data:** £121 order · £50 + £30 vouchers + £41 card
- **Steps:**
  1. Apply both and pay
- **Expected:**
  - If allowed: one Redeemed row per voucher, card part £41.00
  - If not allowed: the second is refused

#### NEW-17: Amount typed is the amount used

- **Type:** Rule
- **Data:** £176 order · VCH-M100
- **Steps:**
  1. Type £65, pay £111 by card
- **Expected:**
  - Exactly £65.00 is taken; balance £35.00

### New: Refund

#### NEW-18: Custom refund, one part

- **Type:** Rule
- **Data:** TC-001 order
- **Steps:**
  1. Refund custom £50
- **Expected:**
  - Refund £50.00; £71.00 still refundable
  - Refund row is −£50.00 plus the Ryse fee returned. That amount is open (Q3)

#### NEW-19: Partial refund of an unused voucher

- **Type:** Rule
- **Data:** VCH-M150 by card
- **Steps:**
  1. Refund custom £50
- **Expected:**
  - Expected result is open (Q9)

#### NEW-20: Refund of an order paid fully by voucher

- **Type:** Rule
- **Data:** TC-051 order
- **Steps:**
  1. Open the refund
- **Expected:**
  - Maximum is £0.00, because there is no card part
  - The voucher is not reinstated

#### NEW-21: Refund takes pay-in below zero

- **Type:** Rule
- **Data:** Pay-in £50 · refund £121
- **Steps:**
  1. Refund, then run the cycle
- **Expected:**
  - The refund goes through; pay-in is −£71.00
  - Nothing is settled or paid until later money covers it

#### NEW-22: Refund approved twice

- **Type:** Proposed
- **Data:** TC-001 order
- **Steps:**
  1. Click approve twice, or send it twice
- **Expected:**
  - One refund and one refund row

#### NEW-23: Returned Ryse fee in Repayd

- **Type:** Rule
- **Data:** TC-067 order
- **Steps:**
  1. Check the Ryse channel and pay-in ledgers
- **Expected:**
  - £4.00 comes back to the hotel. How it moves is open (Q4)

### New: Payout cycle

#### NEW-24: Ryse oldest first, with the stop rule

- **Type:** Rule
- **Data:** £10 available · pending Ryse payouts £4, £8, £1, oldest first
- **Steps:**
  1. Run the cycle
- **Expected:**
  - £4 Settled. £8 cannot be covered, so the cycle stops there
  - £1 also stays Pending; it is not skipped to

#### NEW-25: Exactly the minimum payout

- **Type:** Rule
- **Data:** Minimum £50.00 · hotel total £50.00, then £49.99
- **Steps:**
  1. Run the cycle for each
- **Expected:**
  - £50.00 is paid
  - £49.99 stays Pending

#### NEW-26: Biweekly and monthly hotels

- **Type:** Rule
- **Data:** One hotel on each schedule
- **Steps:**
  1. Close each period
- **Expected:**
  - One summary per period, with the right dates

#### NEW-27: Repayd transfer fails

- **Type:** Rule
- **Data:** A pending Ryse payout
- **Steps:**
  1. Make the transfer fail
- **Expected:**
  - Status stays Pending, because it is marked only after the money moves

### New: Access

#### NEW-28: A hotel cannot see another hotel

- **Type:** Rule
- **Data:** Two hotel logins
- **Steps:**
  1. Open Payouts in each
- **Expected:**
  - Each sees only its own rows, summary and export

### New: Payment

#### NEW-29: Payment stays pending

- **Type:** Proposed
- **Data:** Payment link sent, not paid
- **Steps:**
  1. Check the order and payouts
- **Expected:**
  - Status Pending Payment, and no payout rows

#### NEW-30: Same payment submitted twice

- **Type:** Proposed
- **Data:** PRD-01 order
- **Steps:**
  1. Click Pay twice quickly
- **Expected:**
  - One capture, one order, one payout row

#### NEW-31: Two customers pay at the same time

- **Type:** Proposed
- **Data:** Two orders, same product and hotel
- **Steps:**
  1. Pay together
- **Expected:**
  - Two separate orders, each with the right rows

#### NEW-32: Late payment confirmation

- **Type:** Proposed
- **Data:** PRD-01 order
- **Steps:**
  1. Delay the confirmation from Repayd
- **Expected:**
  - Pending until it arrives, then Confirmed once
  - The payout uses the payment date

#### NEW-33: Payment confirmation never arrives

- **Type:** Proposed
- **Data:** PRD-01 order
- **Steps:**
  1. Block the confirmation
- **Expected:**
  - The paid order is found and reported, not left Pending for ever

#### NEW-34: Repayd times out or returns an error

- **Type:** Proposed
- **Data:** PRD-01 order
- **Steps:**
  1. Simulate a timeout, then an error
- **Expected:**
  - No payout rows until payment is confirmed
  - A retry does not charge twice

#### NEW-35: Zero, negative or invalid amount

- **Type:** Proposed
- **Data:** Amounts £0, −£1 and "abc"
- **Steps:**
  1. Try each
- **Expected:**
  - Refused; nothing is sent to Repayd
  - A £0 card part has no gateway fee

#### NEW-36: Amount with pennies

- **Type:** Proposed
- **Data:** £19.99 product · Pickup · Card
- **Steps:**
  1. Place the order
- **Expected:**
  - Tax £2.00, collected £21.99, gateway £0.87, Ryse fee £0.80
  - Hotel payout **£20.32**

#### NEW-37: Very large amount

- **Type:** Proposed
- **Data:** £10,000 product · Pickup · Card
- **Steps:**
  1. Place the order
- **Expected:**
  - Collected £11,000.00, gateway £385.10, Ryse fee £400.00
  - Hotel payout **£10,214.90**, or a clear limit message

#### NEW-38: Very small amount

- **Type:** Proposed
- **Data:** £1 product · Pickup · Card
- **Steps:**
  1. Place the order
- **Expected:**
  - Collected £1.10, gateway £0.14, Ryse fee £0.04
  - Hotel payout **£0.92**, not below £0

### New: Process

#### NEW-39: Saving the payout row fails

- **Type:** Proposed
- **Data:** PRD-01 order paid by card
- **Steps:**
  1. Make the save fail once
- **Expected:**
  - The row is created on retry, once only

#### NEW-40: A workflow step fails

- **Type:** Proposed
- **Data:** Any paid order
- **Steps:**
  1. Stop the workflow after capture
- **Expected:**
  - The order is flagged; a rerun completes it without duplicates

#### NEW-41: Repayd and Ryse records differ

- **Type:** Proposed
- **Data:** One capture changed or missing on one side
- **Steps:**
  1. Run the reconciliation
- **Expected:**
  - The difference is reported with order ID and amount

## 5. Coverage of your original scenario list

| Scenario | Cases |
|---|---|
| Successful payment | TC-001, TC-014, TC-063 |
| Failed payment | TC-060 |
| Pending payment | TC-061, NEW-29 |
| Duplicate payment request | NEW-30 |
| Duplicate webhook | TC-099 |
| Delayed webhook | NEW-32 |
| Missing webhook | NEW-33 |
| Partial refund | TC-068, TC-069, NEW-18, NEW-19 |
| Full refund | TC-067, TC-072, TC-073, TC-077, TC-078 |
| Invalid or zero amount | NEW-35 |
| Decimal amounts | NEW-06, NEW-36 |
| Large amounts | NEW-37 |
| Commission (Ryse fee) boundaries | TC-051, TC-052, TC-058, TC-065, NEW-38 |
| Tax boundaries | TC-002, TC-003, TC-007, TC-014, NEW-01 |
| API timeout, gateway error, retry | NEW-34 |
| Database update failure | NEW-39 |
| Workflow failure | NEW-40 |
| Concurrent payments | NEW-31, NEW-13 |
| Reconciliation mismatch | TC-096, NEW-41 |
| Idempotency | TC-099, TC-102, NEW-10, NEW-22 |

## 6. Amounts to expect on staging

If the rules are followed, but with staging's 1.9% + £0.10 gateway fee and 5% service charge. The amount is the hotel payout for products and the treasury for vouchers. Delivery is still charged once per order, so orders with several product lines will differ until Q6 is settled.

| Case | Gateway, documents | Payout or treasury, documents | Gateway, staging | Payout or treasury, staging |
|---|---|---|---|---|
| TC-001, 003, 006, 063 | £4.34 | £112.66 | £2.40 | £114.60 |
| TC-005 | £8.96 | £122.93 / £112.31 | £4.70 | £119.84 / £109.06 |
| TC-007 | £4.72 | £122.88 | £2.50 | £119.80 |
| TC-009 | £3.95 | £102.45 | £2.19 | £104.21 |
| TC-010, 012 | £6.26 | £112.70 / £51.04 | £3.44 | £114.63 / £51.93 |
| TC-011 | £8.96 | £112.71 / £122.53 | £4.91 | £114.65 / £124.64 |
| TC-013 | £2.80 | £31.00 / £20.40 / £20.40 | £1.56 | £31.53 / £20.75 / £20.76 |
| TC-014 | £5.35 | £138.65 | £2.95 | £141.05 |
| TC-015 | £3.60 | £92.40 | £2.00 | £94.00 |
| TC-016 | £4.34 | £112.26 | £2.29 | £109.01 |
| TC-017 | £3.95 | £102.05 | £2.19 | £103.81 |
| TC-018 | £6.45 | £168.45 | £3.39 | £163.56 |
| TC-019 | £2.90 | £73.90 | £1.62 | £75.18 |
| TC-020 | £5.35 | £46.22 / £46.22 / £46.21 | £2.95 | £47.02 / £47.02 / £47.01 |
| TC-021 | £0.00 | −£4.00 | £0.00 | −£4.00 |
| TC-025 | £3.25 | £83.15 | £1.81 | £84.59 |
| TC-049 | £2.59 | £66.06 | £1.45 | £67.20 |
| TC-050 | £0.00 | −£2.35 | £0.00 | −£2.35 |
| TC-051 | £0.00 | £0.00 | £0.00 | £0.00 |
| TC-052 | £0.24 | £3.60 | £0.18 | £3.66 |
| TC-053 | £3.99 | £71.05 / £32.18 | £2.21 | £72.27 / £32.74 |
| TC-054 | £2.55 | £64.65 | £1.43 | £65.77 |
| TC-057 | £6.82 | £63.27 / £51.90 / £63.04 | £3.64 | £63.53 / £52.12 / £60.44 |
| TC-058 | £0.00 | £0.00 | £0.00 | £0.00 |
| TC-059 | £0.00 | −£4.00 | £0.00 | −£4.00 |
| TC-064 | £0.00 | −£4.00 / −£4.00 / −£4.40 | £0.00 | −£4.00 / −£4.00 / −£4.20 |
| TC-095 | £1.26 | £30.94 | £0.73 | £31.47 |
