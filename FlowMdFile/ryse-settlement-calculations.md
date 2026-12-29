# Ryse settlement report: calculations and formulas

Source: `Copy of Ryse_Settlement Report.xlsx` (5 sheets, 751 formulas). This file covers every sheet, case and formula in the workbook.

**What was checked:** all 751 formulas were recalculated separately with decimal arithmetic, and every result matches the value stored in the workbook. This shows the arithmetic is consistent. It does not show that each rule is what the business intends, or that the live system follows it.

**Where the sheets disagree:** the rules below are written as the workbook has them, not corrected. [Section 8](#8-contradictions-and-questions) lists the conflicts to settle before the rules are used for testing.

**Reading the tables:** results are shown to at most 4 decimals. `{r}` in a formula means "this row". Row and column references are the workbook's own.

## Contents

1. [Rates and terms](#1-rates-and-terms)
2. [Rules by case](#2-rules-by-case)
3. [Sheet 1: Pro-rated Item Split](#3-sheet-1-pro-rated-item-split)
4. [Sheet 2: Voucher Ledger](#4-sheet-2-voucher-ledger)
5. [Sheet 3: Hotel Order - Item Report](#5-sheet-3-hotel-order---item-report)
6. [Sheet 4: Ryse Order - Item Report](#6-sheet-4-ryse-order---item-report)
7. [Sheet 5: Sale & Tax Calculation](#7-sheet-5-sale--tax-calculation)
8. [Contradictions and questions](#8-contradictions-and-questions)
9. [Not covered by the workbook](#9-not-covered-by-the-workbook)
10. [Appendix: every formula and result](#10-appendix-every-formula-and-result)

## 1. Rates and terms

| Item | Value in the workbook | Applied to |
|---|---|---|
| Tax on item | 10% | Item base price. 0% for the "no tax" monetary voucher |
| Tax on shipment | 10% | Shipment fee |
| Ryse fee | 4% | Item base price only, never tax or shipment |
| Gateway fee | 3%, as an example. The report headers say to use the "exact fee of Stripe" | Amount paid into the Ryse gateway, including tax and shipment |
| Expired voucher split | 70% property, 30% Ryse | Treasury balance left at expiry |

- **Item base price:** item price less discount. The price includes service charge.
- **Item total:** item including tax, plus shipment including tax.
- **Collected by Ryse:** money that went through the Ryse gateway. It is 0 for any other payment mode.
- **Treasury:** money held for a voucher until it is redeemed, expires or is refunded.
- **Hotel payout:** what Ryse pays the property. A negative figure means the property owes Ryse.

## 2. Rules by case

### 2.1 Orders (sheets 3 and 4)

Here `Item` is the item including tax and `Shipment` is the shipment including tax.

| Case | Collected by Ryse | Gateway fee | Ryse fee | Held in treasury | Hotel payout | Example rows |
|---|---|---|---|---|---|---|
| Product, paid through Ryse | Item + Shipment | 3% x Item, and 3% x Shipment | 4% x base price | 0 | Collected - both gateway fees - Ryse fee | 3, 4, 6 |
| Voucher with tax, paid through Ryse | Item + Shipment | 3% x Item, and 3% x Shipment | 4% x base price | Item - item gateway fee - Ryse fee | Shipment - shipment gateway fee | 5 |
| Monetary voucher, no tax, with shipment | Base price + Shipment | 3% x base price, and 3% x Shipment | 4% x base price | Base price - item gateway fee - Ryse fee | Shipment - shipment gateway fee | 7 |
| Monetary voucher, no tax, no shipment | Base price | 3% x base price | 4% x base price | Base price - gateway fee - Ryse fee | 0 | 8 |
| Voucher paid offline or through the hotel's own gateway | 0 | 0 | 4% x base price | 0 | -(Ryse fee) | 9, 10, 11 |
| Compensatory voucher | 0 | 0 | 4% x base price in the formula, but the note says no fee ([C1](#c1-ryse-fee-on-complimentary-vouchers)) | 0 | -(Ryse fee) in the formula | 12 |

### 2.2 Refunds (sheets 3 and 4)

The formulas are as written. Several conflict with their own labels: see [C2](#c2-product-refunds) and [C3](#c3-voucher-refunds).

| Case | Hotel payout formula, in words | Example result | Row |
|---|---|---|---|
| Product via Ryse: full (shipment + gateway) | -(Collected) | -1,109.90 | 13 |
| Product via Ryse: with shipment, excluding gateway | -(Collected - item gateway fee - Ryse fee) | -1,036.90 | 14 |
| Product via Ryse: item only | -(Collected - Shipment - item gateway fee - Ryse fee - shipment gateway fee) | -1,026.703 | 15 |
| Voucher via Ryse: all three refund types | +(Item gateway fee + shipment gateway fee + Ryse fee) | 33.5118 | 16, 17, 18 |
| Voucher offline: full (shipment + gateway + Ryse) | -(Ryse fee) | -40 | 19 |
| Voucher offline: with shipment, or item only | 0 (typed, not calculated) | 0 | 20, 21 |

### 2.3 What the customer gets back (sheet 5)

| Refund option | Rule in the sheet | Who bears the cost |
|---|---|---|
| Excluding shipping | Customer paid - gateway fee - shipment - shipment tax | Customer bears the gateway fee and shipping |
| Including shipping | Customer paid - gateway fee | Customer bears the gateway fee |
| Everything | Customer paid | Hotel covers the gateway fee; Ryse collects it from a future payout |

### 2.4 Voucher life cycle (sheet 2)

| Event | Treasury and payout rule | Goes to |
|---|---|---|
| Voucher issued | Payout 0; the full amount stays in treasury | Treasury |
| Redeemed | Payout = redeemed amount / voucher base value x treasury amount on the row | Property |
| Expired, property share | 70% of the previous closing balance | Property |
| Expired, Ryse share | 30% of the previous closing balance | Ryse |
| Refunded | Treasury -119.27, payout 0 | Marked "To Property" |
| Complimentary voucher issued | Treasury 0, payout 0 | No action |
| Reinstated after expiry | Treasury = property share + Ryse share; both expiry payouts are reversed as negatives | Treasury, with reversals against Property and Ryse |

### 2.5 Splitting one order across payments (sheet 1)

When an order is paid partly by voucher and partly by card, only the card amount is shared across the items:

- **Paid into Ryse gateway** = order total - monetary voucher payment
- **Item collected** = item including tax / order total x paid into Ryse gateway
- **Shipment collected** = shipment including tax / order total x paid into Ryse gateway
- **Item gateway fee** = item collected / paid into Ryse gateway x total gateway fee
- **Shipment gateway fee** = shipment collected / paid into Ryse gateway x total gateway fee
- **Ryse fee** = 4% x item base price
- **Hotel gets paid, product** = item collected + shipment collected - both gateway fees - Ryse fee
- **Hotel gets paid, voucher** = shipment collected - shipment gateway fee - Ryse fee
- **Treasury, voucher** = item collected - item gateway fee. For products it is 0

The workbook writes this as `(G3/$F$7%)*$F$10/100`. The `%` and the `/100` cancel out, so it equals `G3 / F7 * F10`.

## 3. Sheet 1: Pro-rated Item Split

### 3.1 Order paid by voucher and card

Sheet note: "Order with multiple payments ie Voucher redemption and Credit Card Prorate the exact amount collected by Ryse into respective order items The Stripe fee should be pro-rated too"

**Prices**

| Row | A: Order Item | B: Type | C: Item Price (Includes Service Charge) | D: Item Discount | E: Item Base Price (Includes Service Charge) | F: Item Tax | G: Item Inc. Tax | H: Shipment | I: Shipment Tax | J: Shipment Inc Tax | K: Item Total |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | Item 1 | Product | 350 | 0 | 350 | 35 | 385 | 10 | 1 | 11 | 396 |
| 4 | Item 2 | Voucher (No Tax, No Ship) | 150 | 0 | 150 | 0 | 150 | 0 | 0 | 0 | 150 |
| 5 | Item 2 | Voucher (With Shipment) | 250 | 0 | 250 | 25 | 275 | 10 | 1 | 11 | 286 |
| 6 |  | TOTAL |  |  | 750 | 60 | 810 | 20 | 2 | 22 | 832 |

**Split and settlement**

| Row | A: Order Item | B: Type | L: Prorated - Item Collected By Ryse ($) | M: Prorated - Shipment Collected By Ryse ($) | N: Prorated - Item Gateway Fee ($) | O: Prorated - Shipment Gateway Fee ($) | P: Ryse fee | Q: Hotel gets paid | R: Treasury |
|---|---|---|---|---|---|---|---|---|---|
| 3 | Item 1 | Product | 315.5889 | 9.0168 | 9.4677 | 0.2705 | 14 | 300.8676 | 0 |
| 4 | Item 2 | Voucher (No Tax, No Ship) | 122.9567 | 0 | 3.6887 | 0 | 6 | -6 | 119.268 |
| 5 | Item 2 | Voucher (With Shipment) | 225.4207 | 9.0168 | 6.7626 | 0.2705 | 10 | -1.2537 | 218.6581 |
| 6 |  | TOTAL | 663.9663 | 18.0337 | 19.919 | 0.541 | 30 | 293.6139 | 337.9261 |

**Formulas**

| Col | Field | Rows | Formula |
|---|---|---|---|
| E | Item Base Price (Includes Service Charge) | 3-5 | `=C{r}-D{r}` |
| E | Item Base Price (Includes Service Charge) | 6 | `=SUM(E3:E5)` |
| F | Item Tax | 3, 5 | `=10%*E{r}` |
| F | Item Tax | 4 | typed value: 0 |
| F | Item Tax | 6 | `=SUM(F3:F5)` |
| G | Item Inc. Tax | 3-5 | `=E{r}+F{r}` |
| G | Item Inc. Tax | 6 | `=SUM(G3:G5)` |
| H | Shipment | 3-5 | typed value: 10, 0 |
| H | Shipment | 6 | `=SUM(H3:H5)` |
| I | Shipment Tax | 3-5 | `=H{r}*0.1` |
| I | Shipment Tax | 6 | `=SUM(I3:I5)` |
| J | Shipment Inc Tax | 3-5 | `=H{r}+I{r}` |
| J | Shipment Inc Tax | 6 | `=SUM(J3:J5)` |
| K | Item Total | 3-5 | `=G{r}+J{r}` |
| K | Item Total | 6 | `=SUM(K3:K5)` |
| L | Prorated - Item Collected By Ryse ($) | 3-5 | `=(G{r}/$F$7%)*$F$10/100` |
| L | Prorated - Item Collected By Ryse ($) | 6 | `=SUM(L3:L5)` |
| M | Prorated - Shipment Collected By Ryse ($) | 3-5 | `=(J{r}/$F$7%)*$F$10/100` |
| M | Prorated - Shipment Collected By Ryse ($) | 6 | `=SUM(M3:M5)` |
| N | Prorated - Item Gateway Fee ($) | 3-5 | `=(L{r}/$F$10%)*$F$11/100` |
| N | Prorated - Item Gateway Fee ($) | 6 | `=SUM(N3:N5)` |
| O | Prorated - Shipment Gateway Fee ($) | 3-5 | `=(M{r}/$F$10%)*$F$11/100` |
| O | Prorated - Shipment Gateway Fee ($) | 6 | `=SUM(O3:O5)` |
| P | Ryse fee | 3-5 | `=E{r}*0.04` |
| P | Ryse fee | 6 | `=SUM(P3:P5)` |
| Q | Hotel gets paid | 3-5 | `=if(B{r}="Product", (L{r}+M{r})-N{r}-O{r}-P{r}, M{r}-O{r}-P{r})` |
| Q | Hotel gets paid | 6 | `=SUM(Q3:Q5)` |
| R | Treasury | 3 | typed value: 0 |
| R | Treasury | 4-5 | `=L{r}-N{r}` |
| R | Treasury | 6 | `=SUM(R3:R5)` |

**Order totals**

| Cell | Label | Formula or typed value | Result |
|---|---|---|---|
| F7 | Order Total | `=G6+J6` | 832 |
| F8 | Payment By Monetary Voucher | typed value | 150 |
| F9 | Payment received by Hotel | typed value | 0 |
| F10 | Payment into Ryse Gateway | `=F7-F8` | 682 |
| F11 | Gateway Fee | `=F10*0.03` | 20.46 |
| F12 | TOTAL ORDER DUES | `=F7-F8-F9-F10` | 0 |

Check: hotel 293.6139 + treasury 337.9261 + Ryse fee 30 + gateway fee 20.46 = 682, the amount paid into the gateway.

### 3.2 Order collected by the hotel directly

Sheet note: "If collected by Hotel directly". Nothing goes through Ryse, so every split is 0 and the hotel owes the Ryse fee of 30.

**Prices**

| Row | A: Order Item | B: Type | C: Item Price (Includes Service Charge) | D: Item Discount | E: Item Base Price (Includes Service Charge) | F: Item Tax | G: Item Inc. Tax | H: Shipment | I: Shipment Tax | J: Shipment Inc Tax | K: Item Total |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 16 | Item 1 | Product | 350 | 0 | 350 | 35 | 385 | 10 | 1 | 11 | 396 |
| 17 | Item 2 | Voucher (No Tax, No Ship) | 150 | 0 | 150 | 0 | 150 | 0 | 0 | 0 | 150 |
| 18 | Item 2 | Voucher (With Shipment) | 250 | 0 | 250 | 25 | 275 | 10 | 1 | 11 | 286 |
| 19 |  | TOTAL |  |  | 750 | 60 | 810 | 20 | 2 | 22 | 832 |

**Split and settlement**

| Row | A: Order Item | B: Type | L: Prorated - Item Collected By Ryse ($) | M: Prorated - Shipment Collected By Ryse ($) | N: Prorated - Item Gateway Fee ($) | O: Prorated - Shipment Gateway Fee ($) | P: Ryse fee | Q: Hotel gets paid | R: Treasury |
|---|---|---|---|---|---|---|---|---|---|
| 16 | Item 1 | Product | 0 | 0 | 0 | 0 | 14 | -14 | 0 |
| 17 | Item 2 | Voucher (No Tax, No Ship) | 0 | 0 | 0 | 0 | 6 | -6 | 0 |
| 18 | Item 2 | Voucher (With Shipment) | 0 | 0 | 0 | 0 | 10 | -10 | 0 |
| 19 |  | TOTAL | 0 | 0 | 0 | 0 | 30 | -30 | 0 |

**Formulas**

| Col | Field | Rows | Formula |
|---|---|---|---|
| E | Item Base Price (Includes Service Charge) | 16-18 | `=C{r}-D{r}` |
| E | Item Base Price (Includes Service Charge) | 19 | `=SUM(E16:E18)` |
| F | Item Tax | 16, 18 | `=10%*E{r}` |
| F | Item Tax | 17 | typed value: 0 |
| F | Item Tax | 19 | `=SUM(F16:F18)` |
| G | Item Inc. Tax | 16-18 | `=E{r}+F{r}` |
| G | Item Inc. Tax | 19 | `=SUM(G16:G18)` |
| H | Shipment | 16-18 | typed value: 10, 0 |
| H | Shipment | 19 | `=SUM(H16:H18)` |
| I | Shipment Tax | 16-18 | `=H{r}*0.1` |
| I | Shipment Tax | 19 | `=SUM(I16:I18)` |
| J | Shipment Inc Tax | 16-18 | `=H{r}+I{r}` |
| J | Shipment Inc Tax | 19 | `=SUM(J16:J18)` |
| K | Item Total | 16-18 | `=G{r}+J{r}` |
| K | Item Total | 19 | `=SUM(K16:K18)` |
| L | Prorated - Item Collected By Ryse ($) | 16-18 | `=iferror((G{r}/$F$20%)*$F$23/100,0)` |
| L | Prorated - Item Collected By Ryse ($) | 19 | `=SUM(L16:L18)` |
| M | Prorated - Shipment Collected By Ryse ($) | 16-18 | `=iferror((H{r}/$F$20%)*$F$23/100,0)` |
| M | Prorated - Shipment Collected By Ryse ($) | 19 | `=SUM(M16:M18)` |
| N | Prorated - Item Gateway Fee ($) | 16-18 | `=iferror((L{r}/$F$23%)*$F$24/100,0)` |
| N | Prorated - Item Gateway Fee ($) | 19 | `=SUM(N16:N18)` |
| O | Prorated - Shipment Gateway Fee ($) | 16-18 | `=iferror((M{r}/$F$23%)*$F$24/100,0)` |
| O | Prorated - Shipment Gateway Fee ($) | 19 | `=SUM(O16:O18)` |
| P | Ryse fee | 16-18 | `=E{r}*0.04` |
| P | Ryse fee | 19 | `=SUM(P16:P18)` |
| Q | Hotel gets paid | 16-18 | `=if(B{r}="Product", (L{r}+M{r})-N{r}-O{r}-P{r}, M{r}-O{r}-P{r})` |
| Q | Hotel gets paid | 19 | `=SUM(Q16:Q18)` |
| R | Treasury | 16-18 | `=L{r}-N{r}` |
| R | Treasury | 19 | `=SUM(R16:R18)` |

**Order totals**

| Cell | Label | Formula or typed value | Result |
|---|---|---|---|
| F20 | Order Total | `=G19+J19` | 832 |
| F21 | Payment By Monetary Voucher | typed value | 0 |
| F22 | Payment received by Hotel | typed value | 832 |
| F23 | Payment into Ryse Gateway | `=F20-F22` | 0 |
| F24 | Gateway Fee | `=F23*0.03` | 0 |
| F25 | TOTAL ORDER DUES | `=F20-F21-F22-F23` | 0 |

`IFERROR(..., 0)` returns 0 where the gateway amount is 0, which would otherwise be a division by zero.

### 3.3 Hotel issues a complimentary voucher

Sheet note: "HOTEL ISSUES A COMP VOUCHER NOTE> NO RYSE FEE SUGGESTION > BRING 0 value in to ITEM TOTAL thus there is no payment expected". The discount equals the price, so the base price and Ryse fee are 0. Item 2 still has a shipment charge of 11.

**Prices**

| Row | A: Order Item | B: Type | C: Item Price (Includes Service Charge) | D: Item Discount | E: Item Base Price (Includes Service Charge) | F: Item Tax | G: Item Inc. Tax | H: Shipment | I: Shipment Tax | J: Shipment Inc Tax | K: Item Total |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 29 | Item 1 | Voucher (No Tax, No Ship) | 150 | 150 | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 30 | Item 2 | Product | 350 | 350 | 0 | 0 | 0 | 10 | 1 | 11 | 11 |
| 31 |  | TOTAL |  |  | 0 | 0 | 0 | 10 | 1 | 11 | 11 |

**Split and settlement**

| Row | A: Order Item | B: Type | L: Prorated - Item Collected By Ryse ($) | M: Prorated - Shipment Collected By Ryse ($) | N: Prorated - Item Gateway Fee ($) | O: Prorated - Shipment Gateway Fee ($) | P: Ryse fee | Q: Hotel gets paid | R: Treasury |
|---|---|---|---|---|---|---|---|---|---|
| 29 | Item 1 | Voucher (No Tax, No Ship) | 0 | 0 | 0 | 0 | 0 | 0 | 0 |
| 30 | Item 2 | Product | 0 | 11 | 0 | 0.33 | 0 | 10.67 | 0 |
| 31 |  | TOTAL | 0 | 11 | 0 | 0.33 | 0 | 10.67 | 0 |

**Formulas**

| Col | Field | Rows | Formula |
|---|---|---|---|
| E | Item Base Price (Includes Service Charge) | 29-30 | `=C{r}-D{r}` |
| E | Item Base Price (Includes Service Charge) | 31 | `=SUM(E29:E30)` |
| F | Item Tax | 29 | typed value: 0 |
| F | Item Tax | 30 | `=10%*E{r}` |
| F | Item Tax | 31 | `=SUM(F29:F30)` |
| G | Item Inc. Tax | 29-30 | `=E{r}+F{r}` |
| G | Item Inc. Tax | 31 | `=SUM(G29:G30)` |
| H | Shipment | 29-30 | typed value: 0, 10 |
| H | Shipment | 31 | `=SUM(H29:H30)` |
| I | Shipment Tax | 29-30 | `=H{r}*0.1` |
| I | Shipment Tax | 31 | `=SUM(I29:I30)` |
| J | Shipment Inc Tax | 29-30 | `=H{r}+I{r}` |
| J | Shipment Inc Tax | 31 | `=SUM(J29:J30)` |
| K | Item Total | 29-30 | `=G{r}+J{r}` |
| K | Item Total | 31 | `=SUM(K29:K30)` |
| L | Prorated - Item Collected By Ryse ($) | 29-30 | `=iferror((G{r}/$F32%)*$F35/100,0)` |
| L | Prorated - Item Collected By Ryse ($) | 31 | `=SUM(L29:L30)` |
| M | Prorated - Shipment Collected By Ryse ($) | 29-30 | `=iferror((J{r}/$F$32%)*$F$35/100,0)` |
| M | Prorated - Shipment Collected By Ryse ($) | 31 | `=SUM(M29:M30)` |
| N | Prorated - Item Gateway Fee ($) | 29-30 | `=iferror((L{r}/$F$35%)*$F$36/100,0)` |
| N | Prorated - Item Gateway Fee ($) | 31 | `=SUM(N29:N30)` |
| O | Prorated - Shipment Gateway Fee ($) | 29-30 | `=iferror((M{r}/$F$35%)*$F$36/100,0)` |
| O | Prorated - Shipment Gateway Fee ($) | 31 | `=SUM(O29:O30)` |
| P | Ryse fee | 29-30 | `=E{r}*0.04` |
| P | Ryse fee | 31 | `=SUM(P29:P30)` |
| Q | Hotel gets paid | 29-30 | `=if(B{r}="Product", (L{r}+M{r})-N{r}-O{r}-P{r}, M{r}-O{r}-P{r})` |
| Q | Hotel gets paid | 31 | `=SUM(Q29:Q30)` |
| R | Treasury | 29 | `=L{r}-N{r}` |
| R | Treasury | 30 | typed value: 0 |
| R | Treasury | 31 | `=SUM(R29:R30)` |

**Order totals**

| Cell | Label | Formula or typed value | Result |
|---|---|---|---|
| F32 | Order Total | `=G31+J31` | 11 |
| F33 | Payment By Monetary Voucher | typed value | 0 |
| F34 | Payment received by Hotel | typed value | 0 |
| F35 | Payment into Ryse Gateway | typed value | 11 |
| F36 | Gateway Fee | `=F35*0.03` | 0.33 |
| F37 | TOTAL ORDER DUES | `=F32-F33-F34-F35` | 0 |

## 4. Sheet 2: Voucher Ledger

**Entries**

| Row | A: Date | B: Order ID | C: Order Item ID | D: Property Id | E: Voucher ID | F: Transaction Type | G: Voucher Base Value |
|---|---|---|---|---|---|---|---|
| 2 | D1 | ORD-1 | ITEM1 | P1 | VCH-1223 | Voucher Issued | 150 |
| 3 | D2 | ORD-2 | ITEM2 | P1 | VCH-1223 | Redeemed | 150 |
| 4 | D3 | ORD-3 | ITEM3 | P1 | VCH-1223 | Redeemed | 150 |
| 5 | D4 | ORD-4 | ITEM4 | P1 | VCH-1223 | Redeemed | 150 |
| 6 | D5 | ORD-5 | ITEM5 | P2 | VCH-5555 | Voucher Issued | 150 |
| 7 | D6 | ORD-6 | ITEM6 | P2 | VCH-5555 | Redeemed | 150 |
| 8 | D7 | ORD-5 | ITEM5 | P2 | VCH-9999 | Voucher Issued | 150 |
| 9 | D7.1 | ORD-5 | ITEM2 | P2 | VCH-9999 | Redeemed | 150 |
| 10 | D7.2 | ORD-5 | ITEM7 | P2 | VCH-9999 | Expired - Property | 150 |
| 11 | D7.2 | ORD-5 | ITEM8 | P2 | VCH-9999 | Expired - Ryse | 150 |
| 12 | D8 | ORD-7 | ITEM5 | P2 | VCH-3000 | Voucher Issued | 150 |
| 13 | D8.1 | ORD-7 | ITEM7 | P2 | VCH-3000 | Expired - Property | 150 |
| 14 | D8.1 | ORD-7 | ITEM8 | P2 | VCH-3000 | Expired - Ryse | 150 |
| 15 | D9 | ORD-9 | ITEM9 | P2 | VCH-8888 | Refunded | 150 |
| 16 | D10 | ORD-10 | ITEM10 | P2 | VCH-1000 | Comp Voucher Issued | 150 |
| 17 | D7 | ORD-5 | ITEM5 | P2 | VCH-9999 | Voucher Issued | 150 |
| 18 | D7.1 | ORD-5 | ITEM2 | P2 | VCH-9999 | Redeemed | 150 |
| 19 | D7.2 | ORD-5 | ITEM7 | P2 | VCH-9999 | Expired - Property | 150 |
| 20 | D7.2 | ORD-5 | ITEM8 | P2 | VCH-9999 | Expired - Ryse | 150 |
| 23 | D11 | ORD-5 | ITEM5 | P2 | VCH-9999 | Voucher Reinstated | 150 |
| 24 | D11 | ORD-5 | ITEM5 | P2 | VCH-9999 | Reversal - Expired - Property | 150 |
| 25 | D11 | ORD-5 | ITEM5 | P2 | VCH-9999 | Reversal - Expired - Ryse | 150 |
| 27 | D12 | ORD-7 | ITEM5 | P2 | VCH-9999 | Voucher Reinstated | 150 |
| 28 | D12 | ORD-7 | ITEM5 | P2 | VCH-9999 | Reversal - Expired - Property | 150 |
| 29 | D12 | ORD-7 | ITEM5 | P2 | VCH-9999 | Reversal - Expired - Ryse | 150 |

**Balances and outcome**

| Row | H: Treasury Opening Balance | I: Current Balance | J: Redeemed | K: Expiry Amount | L: Remaining Balance | M: Payout | N: Treasury Closing Balance | O: Outcome | P: Settlement Status | Q: note |
|---|---|---|---|---|---|---|---|---|---|---|
| 2 | 119.27 | 150 | 0 |  | 150 | 0 | 119.27 | Send to Treasury | Settled |  |
| 3 | 119.27 | 150 | 25 |  | 125 | 19.8783 | 99.3917 | To Property | Settled |  |
| 4 | 119.27 | 125 | 75 |  | 50 | 59.635 | 59.635 | To Property | Settled |  |
| 5 | 119.27 | 50 | 50 |  | 0 | 39.7567 | 79.5133 | To Property | Settled |  |
| 6 | 119.27 | 150 | 0 |  | 150 | 0 | 119.27 | Send to Treasury | Settled |  |
| 7 | 119.27 | 150 | 50 |  | 100 | 39.7567 | 79.5133 | To Property | Settled |  |
| 8 | 119.27 | 150 | 0 |  | 150 | 0 | 119.27 | Send to Treasury | Settled | Example of Partial Expiry |
| 9 | 119.27 | 150 | 25 |  | 125 | 19.8783 | 99.3917 | To Property | Settled |  |
| 10 | 69.5742 | 125 | 0 | 125 | 0 | 69.5742 | 0 | To Property | Settled | Example of Partial Expiry |
| 11 | 29.8175 | 125 | 0 | 125 | 0 | 29.8175 | 0 | Send to Ryse | Pending | Example of Partial Expiry |
| 12 | 119.27 | 150 | 0 |  | 150 | 0 | 119.27 | Send to Treasury | Settled | Example of Full Expiry |
| 13 | 83.489 | 150 | 0 | 150 | 0 | 83.489 | 0 | To Property | Settled | Example of Full Expiry |
| 14 | 35.781 | 150 | 0 | 150 | 0 | 35.781 | 0 | Send to Ryse | Pending | Example of Full Expiry |
| 15 | -119.27 | 0 | 0 | 0 | 0 | 0 | -119.27 | To Property | Pending |  |
| 16 | 0 | 150 | 0 |  | 150 | 0 | 0 | No Action | Settled |  |
| 17 | 119.27 | 150 | 0 |  | 150 | 0 | 119.27 | Send to Treasury | Settled | Example of Partial Expiry |
| 18 | 119.27 | 150 | 25 |  | 125 | 19.8783 | 99.3917 | To Property | Settled |  |
| 19 | 69.5742 | 125 | 0 | 125 | 0 | 69.5742 | 0 | To Property | Settled | Example of Partial Expiry |
| 20 | 29.8175 | 125 | 0 | 125 | 0 | 29.8175 | 0 | Send to Ryse | Pending | Example of Partial Expiry |
| 23 | 99.3917 | 125 | 0 | 0 | 125 | 0 | 99.3917 | Send to Treasury | Pending |  |
| 24 | -69.5742 |  | 0 | 0 |  | -69.5742 | 0 | To Property | Pending |  |
| 25 | -29.8175 |  | 0 | 0 |  | -29.8175 | 0 | Send to Ryse | Pending |  |
| 27 | 119.27 | 150 | 0 | 0 | 150 | 0 | 119.27 | Send to Treasury | Pending |  |
| 28 | -83.489 |  | 0 | 0 |  | -83.489 | 0 | To Property | Pending |  |
| 29 | -35.781 |  | 0 | 0 |  | -35.781 | 0 | Send to Ryse | Pending |  |

**Formulas**

| Col | Field | Rows | Formula |
|---|---|---|---|
| G | Voucher Base Value | 2-20, 24-25, 28-29 | typed value: 150 |
| G | Voucher Base Value | 23 | `=G10` |
| G | Voucher Base Value | 27 | `=G12` |
| H | Treasury Opening Balance | 2-8, 12, 15-17 | typed value: 119.27, -119.27, 0 |
| H | Treasury Opening Balance | 9 | `=N8` |
| H | Treasury Opening Balance | 10 | `=N9*0.7` |
| H | Treasury Opening Balance | 11 | `=N9*0.3` |
| H | Treasury Opening Balance | 13 | `=N12*0.7` |
| H | Treasury Opening Balance | 14 | `=N12*0.3` |
| H | Treasury Opening Balance | 18 | `=N17` |
| H | Treasury Opening Balance | 19 | `=N18*0.7` |
| H | Treasury Opening Balance | 20 | `=N18*0.3` |
| H | Treasury Opening Balance | 23 | `=H10+H11` |
| H | Treasury Opening Balance | 24 | `=-M10` |
| H | Treasury Opening Balance | 25 | `=-M11` |
| H | Treasury Opening Balance | 27 | `=sum(H13:H14)` |
| H | Treasury Opening Balance | 28 | `=-H13` |
| H | Treasury Opening Balance | 29 | `=-H14` |
| I | Current Balance | 2, 6, 8, 12, 16-17 | `=G{r}` |
| I | Current Balance | 3, 7, 11, 13-15, 20, 23 | typed value: 150, 125, 0 |
| I | Current Balance | 4 | `=L3` |
| I | Current Balance | 5 | `=L4` |
| I | Current Balance | 9 | `=L8` |
| I | Current Balance | 10 | `=L9` |
| I | Current Balance | 18 | `=L17` |
| I | Current Balance | 19 | `=L18` |
| I | Current Balance | 27 | `=I13` |
| K | Expiry Amount | 10-11, 19-20 | `=I{r}` |
| K | Expiry Amount | 13-15, 23-25, 27-29 | typed value: 150, 0 |
| L | Remaining Balance | 2-20, 23, 27 | `=I{r}-J{r}-K{r}` |
| M | Payout | 2-9, 12, 15-18, 23, 27 | `=((J{r})/G{r})*H{r}` |
| M | Payout | 10-11, 13-14, 19-20, 24-25, 28-29 | `=H{r}` |
| N | Treasury Closing Balance | 2-20, 23-25, 27-29 | `=H{r}-M{r}` |

**Cases shown**

- **Rows 2-5:** VCH-1223 is issued, then redeemed in three parts (25, 75, 50) until nothing is left.
- **Rows 6-7:** VCH-5555 is issued and partly redeemed (50).
- **Rows 8-11:** VCH-9999, partial expiry. 25 is redeemed, then the remaining 125 expires and is split 70/30.
- **Rows 12-14:** VCH-3000, full expiry. Nothing is redeemed, and the whole 150 expires and is split 70/30.
- **Row 15:** VCH-8888 is refunded.
- **Row 16:** VCH-1000 is a complimentary voucher, with no money in treasury.
- **Rows 17-20:** an exact repeat of rows 8-11.
- **Rows 23-25:** the partial expiry is reversed because the voucher is reinstated (row 22 heading: "REVERSAL OF TRANSACTION IF VOUCHER IS REINSTATED").
- **Rows 27-29:** the full expiry is reversed for the same reason.

## 5. Sheet 3: Hotel Order - Item Report

Sheet notes: "Standard Format for both tax exclusive and inclusive". Above columns O to R: "Note these 4 values would need to be calculated as per the pro-rated calculation provided in he document".

**Orders and refunds: prices**

| Row | A: Order Id | B: Transaction Type | C: Date | D: Order Item | E: Type | F: Item Base Price | G: Tax on Item | H: Total Item Price (Including Tax) | I: Shipment Fee | J: Tax on Shipment | K: Total Shipment (Including Tax) | L: Item Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | ORD-334 | Order | 14/04/2026 | Bathrobe | Product | 1,000 | 100 | 1,100 | 9 | 0.90 | 9.90 | 1,109.90 |
| 4 | ORD-338 | Order | 13/04/2026 | Cake | Product | 90 | 9 | 99 | 9 | 0.90 | 9.90 | 108.90 |
| 5 | ORD-337 | Order | 13/04/2026 | Spa Voucher | Voucher | 454.5455 | 45.4545 | 500 | 10 | 1 | 11 | 511 |
| 6 | ORD-339 | Order | 14/04/2026 | Wedding Cake | Product | 3,000 | 300 | 3,300 | 9 | 0.90 | 9.90 | 3,309.90 |
| 7 | ORD-340 | Order | 14/04/2026 | Monetary Voucher (with no tax) | Voucher | 500 | 0 | 500 | 10 | 1 | 11 | 511 |
| 8 | ORD-341 | Order | 14/04/2026 | Monetary Voucher (with no tax) | Voucher | 500 | 0 | 500 | 0 | 0 | 0 | 500 |
| 9 | ORD-301 | Order | 13/04/2026 | Lunch Voucher | Voucher | 500 | 50 | 550 | 0 | 0 | 0 | 550 |
| 10 | ORD-341 | Order | 14/04/2026 | Monetary Voucher (with no tax) | Voucher | 500 | 0 | 500 | 0 | 0 | 0 | 500 |
| 11 | ORD-342 | Order | 14/04/2026 | Lunch Voucher | Voucher | 500 | 50 | 550 | 0 | 0 | 0 | 550 |
| 12 | ORD-342 | Order | 14/04/2026 | Lunch Voucher | Voucher | 500 | 50 | 550 | 0 | 0 | 0 | 550 |
| 13 | ORD-009 | Refund - FULL (Includes Shipment + Gateway) | 2026-11-04 (date) | Bathrobe | Product | 1,000 | 100 | 1,100 | 9 | 0.90 | 9.90 | 1,109.90 |
| 14 | ORD-009 | Refund - With Shipment (Includes Shipment) (Excludes Gateway) | 2026-11-04 (date) | Bathrobe | Product | 1,000 | 100 | 1,100 | 9 | 0.90 | 9.90 | 1,109.90 |
| 15 | ORD-009 | Refund  - Item Only | 2026-11-04 (date) | Bathrobe | Product | 1,000 | 100 | 1,100 | 9 | 0.90 | 9.90 | 1,109.90 |
| 16 | ORD-337 | Refund - FULL (Includes Shipment + Gateway) | 2026-12-04 (date) | Spa Voucher | Voucher | 454.5455 | 45.4545 | 500 | 10 | 1 | 11 | 511 |
| 17 | ORD-337 | Refund - With Shipment (Includes Shipment) (Excludes Gateway) | 2026-12-04 (date) | Spa Voucher | Voucher | 454.5455 | 45.4545 | 500 | 10 | 1 | 11 | 511 |
| 18 | ORD-337 | Refund  - Item Only | 2026-12-04 (date) | Spa Voucher | Voucher | 454.5455 | 45.4545 | 500 | 10 | 1 | 11 | 511 |
| 19 | ORD-019 | Refund - FULL (Includes Shipment + Gateway + Ryse) | 2026-11-04 (date) | Spa Voucher | Voucher | 1,000 | 100 | 1,100 | 9 | 0.90 | 9.90 | 1,109.90 |
| 20 | ORD-019 | Refund - With Shipment (Includes Shipment) (Excludes Gateway + Excludes Ryse) | 2026-11-04 (date) | Spa Voucher | Voucher | 1,000 | 100 | 1,100 | 9 | 0.90 | 9.90 | 1,109.90 |
| 21 | ORD-019 | Refund  - Item Only | 2026-11-04 (date) | Spa Voucher | Voucher | 1,000 | 100 | 1,100 | 9 | 0.90 | 9.90 | 1,109.90 |

**Orders and refunds: settlement**

| Row | A: Order Id | D: Order Item | E: Type | M: Payment Mode | N: Gateway Fee | O: Amount Collected By Ryse | P: Gateway Fee eg.. 3% (Item) exact fee of Stripe | Q: Gateway Fee eg 3% (Shipment) exact fee of Stripe | R: Ryse Fee 4% (on Item Base price) | S: Held in Treasury | T: Hotel Payout | U: note |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | ORD-334 | Bathrobe | Product | Ryse | 33.297 | 1,109.90 | 33 | 0.297 | 40 | 0 | 1,036.603 |  |
| 4 | ORD-338 | Cake | Product | Ryse | 3.267 | 108.90 | 2.97 | 0.297 | 3.60 | 0 | 102.033 |  |
| 5 | ORD-337 | Spa Voucher | Voucher | Ryse | 15.33 | 511 | 15 | 0.33 | 18.1818 | 466.8182 | 10.67 |  |
| 6 | ORD-339 | Wedding Cake | Product | Ryse | 99.297 | 3,309.90 | 99 | 0.297 | 120 | 0 | 3,090.603 |  |
| 7 | ORD-340 | Monetary Voucher (with no tax) | Voucher | Ryse | 15.33 | 511 | 15 | 0.33 | 20 | 465 | 10.67 |  |
| 8 | ORD-341 | Monetary Voucher (with no tax) | Voucher | Ryse | 15 | 500 | 15 | 0 | 20 | 465 | 0 |  |
| 9 | ORD-301 | Lunch Voucher | Voucher | Offline | 0 | 0 | 0 | 0 | 20 | 0 | -20 |  |
| 10 | ORD-341 | Monetary Voucher (with no tax) | Voucher | Offline | 0 | 0 | 0 | 0 | 20 | 0 | -20 |  |
| 11 | ORD-342 | Lunch Voucher | Voucher | Hotel - Stripe | 0 | 0 | 0 | 0 | 20 | 0 | -20 |  |
| 12 | ORD-342 | Lunch Voucher | Voucher | Compensatory | 0 | 0 | 0 | 0 | 20 | 0 | -20 | NO > Ryse Fee on COMP vouchers |
| 13 | ORD-009 | Bathrobe | Product | Ryse | 33.297 | 1,109.90 | 33 | 0.297 | 40 | 0 | -1,109.90 | Gateway fee is recovered from the HOTEL Ryse fee is not recovered from the hotel |
| 14 | ORD-009 | Bathrobe | Product | Ryse | 33.297 | 1,109.90 | 33 | 0.297 | 40 | 0 | -1,036.90 | Gateway fee is recovered from the HOTEL Ryse fee is not recovered from the hotel |
| 15 | ORD-009 | Bathrobe | Product | Ryse | 33.297 | 1,109.90 | 33 | 0.297 | 40 | 0 | -1,026.703 | Gateway fee is recovered from the HOTEL Ryse fee is not recovered from the hotel |
| 16 | ORD-337 | Spa Voucher | Voucher | Ryse | 15.33 | 511 | 15 | 0.33 | 18.1818 | 466.8182 | 33.5118 | Gateway fee is recovered from the HOTEL Ryse fee is not recovered from the hotel |
| 17 | ORD-337 | Spa Voucher | Voucher | Ryse | 15.33 | 511 | 15 | 0.33 | 18.1818 | 466.8182 | 33.5118 | Gateway fee is recovered from the HOTEL Ryse fee is not recovered from the hotel |
| 18 | ORD-337 | Spa Voucher | Voucher | Ryse | 15.33 | 511 | 15 | 0.33 | 18.1818 | 466.8182 | 33.5118 | Gateway fee is recovered from the HOTEL Ryse fee is not recovered from the hotel |
| 19 | ORD-019 | Spa Voucher | Voucher | Offline | 0 | 0 | 0 | 0 | 40 | 0 | -40 | Gateway fee is recovered from the HOTEL Ryse fee is not recovered from the hotel |
| 20 | ORD-019 | Spa Voucher | Voucher | Offline | 0 | 0 | 0 | 0 | 40 | 0 | 0 | Gateway fee is recovered from the HOTEL Ryse fee is not recovered from the hotel |
| 21 | ORD-019 | Spa Voucher | Voucher | Offline | 0 | 0 | 0 | 0 | 40 | 0 | 0 | Gateway fee is recovered from the HOTEL Ryse fee is not recovered from the hotel |

Total hotel payout, cell T22: `=SUM(T3:T21)` = 1,057.6115

**Formulas**

| Col | Field | Rows | Formula |
|---|---|---|---|
| G | Tax on Item | 3-6, 9, 11-21 | `=F{r}*0.1` |
| G | Tax on Item | 7-8, 10 | `=F{r}*0` |
| H | Total Item Price (Including Tax) | 3-21 | `=F{r}+G{r}` |
| J | Tax on Shipment | 3-21 | `=I{r}*0.1` |
| K | Total Shipment (Including Tax) | 3-21 | `=I{r}+J{r}` |
| L | Item Total | 3-21 | `=K{r}+H{r}` |
| N | Gateway Fee | 3-21 | `=P{r}+Q{r}` |
| O | Amount Collected By Ryse | 3-21 | `=if(M{r}="Ryse",L{r},0)` |
| P | Gateway Fee eg.. 3% (Item) exact fee of Stripe | 3-21 | `=if(M{r}="Ryse",H{r}*0.03,0)` |
| Q | Gateway Fee eg 3% (Shipment) exact fee of Stripe | 3-21 | `=IF(M{r}="Ryse",K{r}*0.03,0)` |
| R | Ryse Fee 4% (on Item Base price) | 3-21 | `=F{r}*0.04` |
| S | Held in Treasury | 3-6, 16-18 | `=if(E{r} = "Voucher",H{r}-P{r}-R{r},0)` |
| S | Held in Treasury | 7-8 | `=if(E{r} = "Voucher",F{r}-P{r}-R{r},0)` |
| S | Held in Treasury | 9-15, 19-21 | `=if(M{r}="Ryse",if(E{r} = "Voucher",O{r}-P{r}-R{r},0),0)` |
| T | Hotel Payout | 3-12 | `=O{r}-P{r}-R{r}-Q{r}-S{r}` |
| T | Hotel Payout | 13 | `=-(O{r})` |
| T | Hotel Payout | 14 | `=-(O{r}-P{r}-R{r})` |
| T | Hotel Payout | 15 | `=-(O{r}-K{r}-P{r}-R{r}-Q{r})` |
| T | Hotel Payout | 16-18 | `=P{r}+Q{r}+R{r}` |
| T | Hotel Payout | 19 | `=-(R{r})` |
| T | Hotel Payout | 20-21 | typed value: 0 |

## 6. Sheet 4: Ryse Order - Item Report

This has the same 19 rows, amounts and results as sheet 3. The differences are:

- It has no combined "Gateway Fee" column (column N on sheet 3), so later columns sit one letter to the left.
- Row 10's payment mode is "Offline & Hotel Gateway", where sheet 3 says "Offline".
- Two headers are shortened: "Trx Type" and "Trx Date".

Sheet notes: "Standard Format for both tax exclusive and inclusive". Above columns N to Q: "Note these 4 values would need to be calculated as per the pro-rated calculation provided in he document".

**Orders and refunds: prices**

| Row | A: Order Id | B: Trx Type | C: Trx Date | D: Order Item | E: Type | F: Item Base Price | G: Tax on Item | H: Total Item Price (Including Tax) | I: Shipment Fee | J: Tax on Shipment | K: Total Shipment (Including Tax) | L: Item Total |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | ORD-334 | Order | 14/04/2026 | Bathrobe | Product | 1,000 | 100 | 1,100 | 9 | 0.90 | 9.90 | 1,109.90 |
| 4 | ORD-338 | Order | 13/04/2026 | Cake | Product | 90 | 9 | 99 | 9 | 0.90 | 9.90 | 108.90 |
| 5 | ORD-337 | Order | 13/04/2026 | Spa Voucher | Voucher | 454.5455 | 45.4545 | 500 | 10 | 1 | 11 | 511 |
| 6 | ORD-339 | Order | 14/04/2026 | Wedding Cake | Product | 3,000 | 300 | 3,300 | 9 | 0.90 | 9.90 | 3,309.90 |
| 7 | ORD-340 | Order | 14/04/2026 | Monetary Voucher (with no tax) | Voucher | 500 | 0 | 500 | 10 | 1 | 11 | 511 |
| 8 | ORD-341 | Order | 14/04/2026 | Monetary Voucher (with no tax) | Voucher | 500 | 0 | 500 | 0 | 0 | 0 | 500 |
| 9 | ORD-301 | Order | 13/04/2026 | Lunch Voucher | Voucher | 500 | 50 | 550 | 0 | 0 | 0 | 550 |
| 10 | ORD-341 | Order | 14/04/2026 | Monetary Voucher (with no tax) | Voucher | 500 | 0 | 500 | 0 | 0 | 0 | 500 |
| 11 | ORD-342 | Order | 14/04/2026 | Lunch Voucher | Voucher | 500 | 50 | 550 | 0 | 0 | 0 | 550 |
| 12 | ORD-342 | Order | 14/04/2026 | Lunch Voucher | Voucher | 500 | 50 | 550 | 0 | 0 | 0 | 550 |
| 13 | ORD-009 | Refund - FULL (Includes Shipment + Gateway) | 2026-11-04 (date) | Bathrobe | Product | 1,000 | 100 | 1,100 | 9 | 0.90 | 9.90 | 1,109.90 |
| 14 | ORD-009 | Refund - With Shipment (Includes Shipment) (Excludes Gateway) | 2026-11-04 (date) | Bathrobe | Product | 1,000 | 100 | 1,100 | 9 | 0.90 | 9.90 | 1,109.90 |
| 15 | ORD-009 | Refund  - Item Only | 2026-11-04 (date) | Bathrobe | Product | 1,000 | 100 | 1,100 | 9 | 0.90 | 9.90 | 1,109.90 |
| 16 | ORD-337 | Refund - FULL (Includes Shipment + Gateway) | 2026-12-04 (date) | Spa Voucher | Voucher | 454.5455 | 45.4545 | 500 | 10 | 1 | 11 | 511 |
| 17 | ORD-337 | Refund - With Shipment (Includes Shipment) (Excludes Gateway) | 2026-12-04 (date) | Spa Voucher | Voucher | 454.5455 | 45.4545 | 500 | 10 | 1 | 11 | 511 |
| 18 | ORD-337 | Refund  - Item Only | 2026-12-04 (date) | Spa Voucher | Voucher | 454.5455 | 45.4545 | 500 | 10 | 1 | 11 | 511 |
| 19 | ORD-019 | Refund - FULL (Includes Shipment + Gateway + Ryse) | 2026-11-04 (date) | Spa Voucher | Voucher | 1,000 | 100 | 1,100 | 9 | 0.90 | 9.90 | 1,109.90 |
| 20 | ORD-019 | Refund - With Shipment (Includes Shipment) (Excludes Gateway + Excludes Ryse) | 2026-11-04 (date) | Spa Voucher | Voucher | 1,000 | 100 | 1,100 | 9 | 0.90 | 9.90 | 1,109.90 |
| 21 | ORD-019 | Refund  - Item Only | 2026-11-04 (date) | Spa Voucher | Voucher | 1,000 | 100 | 1,100 | 9 | 0.90 | 9.90 | 1,109.90 |

**Orders and refunds: settlement**

| Row | A: Order Id | D: Order Item | E: Type | M: Payment Mode | N: Amount Collected By Ryse | O: Gateway Fee eg.. 3% (Item) exact fee of Stripe | P: Gateway Fee eg 3% (Shipment) exact fee of Stripe | Q: Ryse Fee 4% (on Item Base price) | R: Held in Treasury | S: Hotel Payout | T: note |
|---|---|---|---|---|---|---|---|---|---|---|---|
| 3 | ORD-334 | Bathrobe | Product | Ryse | 1,109.90 | 33 | 0.297 | 40 | 0 | 1,036.603 |  |
| 4 | ORD-338 | Cake | Product | Ryse | 108.90 | 2.97 | 0.297 | 3.60 | 0 | 102.033 |  |
| 5 | ORD-337 | Spa Voucher | Voucher | Ryse | 511 | 15 | 0.33 | 18.1818 | 466.8182 | 10.67 |  |
| 6 | ORD-339 | Wedding Cake | Product | Ryse | 3,309.90 | 99 | 0.297 | 120 | 0 | 3,090.603 |  |
| 7 | ORD-340 | Monetary Voucher (with no tax) | Voucher | Ryse | 511 | 15 | 0.33 | 20 | 465 | 10.67 |  |
| 8 | ORD-341 | Monetary Voucher (with no tax) | Voucher | Ryse | 500 | 15 | 0 | 20 | 465 | 0 |  |
| 9 | ORD-301 | Lunch Voucher | Voucher | Offline | 0 | 0 | 0 | 20 | 0 | -20 |  |
| 10 | ORD-341 | Monetary Voucher (with no tax) | Voucher | Offline & Hotel Gateway | 0 | 0 | 0 | 20 | 0 | -20 |  |
| 11 | ORD-342 | Lunch Voucher | Voucher | Hotel - Stripe | 0 | 0 | 0 | 20 | 0 | -20 |  |
| 12 | ORD-342 | Lunch Voucher | Voucher | Compensatory | 0 | 0 | 0 | 20 | 0 | -20 | NO > Ryse Fee on COMP vouchers |
| 13 | ORD-009 | Bathrobe | Product | Ryse | 1,109.90 | 33 | 0.297 | 40 | 0 | -1,109.90 | Gateway fee is recovered from the HOTEL Ryse fee is not recovered from the hotel |
| 14 | ORD-009 | Bathrobe | Product | Ryse | 1,109.90 | 33 | 0.297 | 40 | 0 | -1,036.90 | Gateway fee is recovered from the HOTEL Ryse fee is not recovered from the hotel |
| 15 | ORD-009 | Bathrobe | Product | Ryse | 1,109.90 | 33 | 0.297 | 40 | 0 | -1,026.703 | Gateway fee is recovered from the HOTEL Ryse fee is not recovered from the hotel |
| 16 | ORD-337 | Spa Voucher | Voucher | Ryse | 511 | 15 | 0.33 | 18.1818 | 466.8182 | 33.5118 | Gateway fee is recovered from the HOTEL Ryse fee is not recovered from the hotel |
| 17 | ORD-337 | Spa Voucher | Voucher | Ryse | 511 | 15 | 0.33 | 18.1818 | 466.8182 | 33.5118 | Gateway fee is recovered from the HOTEL Ryse fee is not recovered from the hotel |
| 18 | ORD-337 | Spa Voucher | Voucher | Ryse | 511 | 15 | 0.33 | 18.1818 | 466.8182 | 33.5118 | Gateway fee is recovered from the HOTEL Ryse fee is not recovered from the hotel |
| 19 | ORD-019 | Spa Voucher | Voucher | Offline | 0 | 0 | 0 | 40 | 0 | -40 | Gateway fee is recovered from the HOTEL Ryse fee is not recovered from the hotel |
| 20 | ORD-019 | Spa Voucher | Voucher | Offline | 0 | 0 | 0 | 40 | 0 | 0 | Gateway fee is recovered from the HOTEL Ryse fee is not recovered from the hotel |
| 21 | ORD-019 | Spa Voucher | Voucher | Offline | 0 | 0 | 0 | 40 | 0 | 0 | Gateway fee is recovered from the HOTEL Ryse fee is not recovered from the hotel |

Total hotel payout, cell S22: `=SUM(S3:S21)` = 1,057.6115

**Formulas**

| Col | Field | Rows | Formula |
|---|---|---|---|
| G | Tax on Item | 3-6, 9, 11-21 | `=F{r}*0.1` |
| G | Tax on Item | 7-8, 10 | `=F{r}*0` |
| H | Total Item Price (Including Tax) | 3-21 | `=F{r}+G{r}` |
| J | Tax on Shipment | 3-21 | `=I{r}*0.1` |
| K | Total Shipment (Including Tax) | 3-21 | `=I{r}+J{r}` |
| L | Item Total | 3-21 | `=K{r}+H{r}` |
| N | Amount Collected By Ryse | 3-21 | `=if(M{r}="Ryse",L{r},0)` |
| O | Gateway Fee eg.. 3% (Item) exact fee of Stripe | 3-21 | `=if(M{r}="Ryse",H{r}*0.03,0)` |
| P | Gateway Fee eg 3% (Shipment) exact fee of Stripe | 3-21 | `=IF(M{r}="Ryse",K{r}*0.03,0)` |
| Q | Ryse Fee 4% (on Item Base price) | 3-21 | `=F{r}*0.04` |
| R | Held in Treasury | 3-6, 16-18 | `=if(E{r} = "Voucher",H{r}-O{r}-Q{r},0)` |
| R | Held in Treasury | 7-8 | `=if(E{r} = "Voucher",F{r}-O{r}-Q{r},0)` |
| R | Held in Treasury | 9-15, 19-21 | `=if(M{r}="Ryse",if(E{r} = "Voucher",N{r}-O{r}-Q{r},0),0)` |
| S | Hotel Payout | 3-12 | `=N{r}-O{r}-Q{r}-P{r}-R{r}` |
| S | Hotel Payout | 13 | `=-(N{r})` |
| S | Hotel Payout | 14 | `=-(N{r}-O{r}-Q{r})` |
| S | Hotel Payout | 15 | `=-(N{r}-K{r}-O{r}-Q{r}-P{r})` |
| S | Hotel Payout | 16-18 | `=O{r}+P{r}+Q{r}` |
| S | Hotel Payout | 19 | `=-(Q{r})` |
| S | Hotel Payout | 20-21 | typed value: 0 |

## 7. Sheet 5: Sale & Tax Calculation

### 7.1 Physical product, tax exclusive

| Row | Item | Formula (column B) | Result | Note |
|---|---|---|---|---|
| 3 | Product Excluding tax | typed value | 90 |  |
| 4 | Tax 10% | `=B3*10%` | 9 |  |
| 5 | Product Including tax | typed value | 99 |  |
| 6 | Shipment | typed value | 9 | Would be updated in the product / voucher by hotel per Item in the card |
| 7 | Shipment Tax 10% | `=B6*0.1` | 0.90 |  |
| 9 | CUSTOMER PAYS | `=B6+B3+B4+B7` | 108.90 |  |
| 11 | PG fee 3% | `=3%*B9` | 3.267 |  |
| 12 | Ryse fee 4% | `=4%*B3` | 3.60 | Not on Tax or Shipment |
| 13 | Total Fees | `=SUM(B11:B12)` | 6.867 |  |
| 14 | Subtotal Product balance | `=B3-B12-B11+B6` | 92.133 |  |
| 15 | Tax | `=B4+B7` | 9.90 |  |
| 17 | TOTAL PAY TO HOTEL | `=B14+B15` | 102.033 | Every Week - after funds arrive from PSP |
| 19 | Refund Options for Hotels |  |  |  |
| 20 | Refund request (excluding shipping) | `=B9-(B11+B6+B7)` | 95.733 | Returned to the customers card less PSP fess and shipping costs |
| 21 | Refund request (Including shipped) | `=B9-(B11)` | 105.633 | Returned to the customers card less PSP fess |
| 22 | Refund request (all) | `=B9` | 108.90 | Refund everything, hotel covers the PG fee |
| 23 |  |  |  | Ryse collects gateway fee from future payout |

### 7.2 Physical product, tax inclusive

| Row | Item | Formula (column G) | Result | Note |
|---|---|---|---|---|
| 3 | Product Including tax | typed value | 99 |  |
| 4 | Tax 10% | `=G3*10%` | 9.90 |  |
| 5 | Product Excluding tax | `=G3-G4` | 89.10 |  |
| 6 | Shipment | typed value | 9 | Would be updated in the product / voucher by hotel per Item in the card |
| 7 | Shipment Tax 10% | `=G6*0.1` | 0.90 | Included in shipping price |
| 8 | Shipment less tax | `=G6-G7` | 8.10 |  |
| 9 | CUSTOMER PAYS | `=G3+G6` | 108 |  |
| 11 | PG fee 3% | `=3%*G9` | 3.24 | On total sale |
| 12 | Ryse fee 4% | `=4%*G5` | 3.564 | Not on Tax or Shipment |
| 13 | Total Fees | `=G11+G12` | 6.804 |  |
| 14 | Subtotal Product balance | `=G5+G8` | 97.20 |  |
| 15 | Total tax | `=G4+G7` | 10.80 | Product + Shipping taxes |
| 17 | TOTAL PAY TO HOTEL | `=G9-G13` | 101.196 | Every Week - after funds arrive from PSP |
| 19 | Refund Options for Hotels |  |  |  |
| 20 | Refund request (excluding shipping) | `=G9-(G11+G6+G7)` | 94.86 | Returned to the customers card less PSP fess and shipping costs |
| 21 | Refund request (Including shipped) | `=G9-(G11)` | 104.76 | Returned to the customers card less PSP fess |
| 22 | Refund request (all) | `=G9` | 108 | Refund everything, hotel covers the PG fee |
| 23 |  |  |  | Ryse collects gateway fee from future payout |

### 7.3 Voucher sale of $99, tax exclusive

| Row | Item | Formula (column B) | Result | Note |
|---|---|---|---|---|
| 25 | Product Excluding tax | typed value | 90 |  |
| 26 | Tax 10% | typed value | 9 |  |
| 27 | Subtotal | `=B25+B26` | 99 |  |
| 28 | Shipment | typed value | 9 | Would be updated in the product / voucher by hotel per Item in the card |
| 29 | Shipment Tax 10% | `=B28*0.1` | 0.90 |  |
| 30 | CUSTOMER PAYS | `=B27+B28+B29` | 108.90 |  |
| 32 | PG fee 3% (Voucher) | `=3%*B30` | 3.267 |  |
| 33 | PG fee 3% (Shipment) | `=(B28+B29)*3%` | 0.297 |  |
| 34 | Ryse fee 4% | `=4%*B25` | 3.60 | This is booked in revenue right away |
| 35 | Total fees | `=SUM(B32:B34)` | 7.164 |  |
| 36 | Shiipping fees | `=B28+B29` | 9.90 | Shipping paid out to hotel when funds received |
| 37 |  | `=B30-(B35+B36)` | 91.836 | Parked with Treasury |
| 38 | Redemption by customer | `=B25+B26` | 99 |  |
| 39 | Settlement at the time of redemption | `=B37` | 91.836 | Every Week - after funds arrive from PSP |
| 41 | Refund options for hotels |  |  |  |
| 42 | Refund request (excluding shipping) | `=B30-(B32+B33+B36)` | 95.436 | Returned to the customers card less PSP fess and shipping costs |
| 43 | Refund request (Including shipped) | `=B30-(B32+B33)` | 105.336 | Returned to the customers card less PSP fess |
| 44 | Refund request (all) | `=B30` | 108.90 | Refund everything, hotel covers the PG fee |
| 45 |  |  |  | Ryse collects gateway fee from future payout |

### 7.4 Voucher sale of $150, tax inclusive

| Row | Item | Formula (column G) | Result | Note |
|---|---|---|---|---|
| 25 | Price lncluding tax | typed value | 150 |  |
| 26 | Tax 10% | `=G25*10%` | 15 |  |
| 27 | Product Price | `=G25-G26` | 135 |  |
| 28 | Shipment | typed value | 9 | Would be updated in the product / voucher by hotel per Item in the card |
| 29 | Shipment Tax 10% | `=G28*0.1` | 0.90 |  |
| 30 | CUSTOMER PAYS | `=G28+G25+G29` | 159.90 |  |
| 32 | PG fee 3% (Voucher) | `=3%*G25` | 4.50 |  |
| 33 | PG fee 3% (Shipment) | `=(G28+G29)*3%` | 0.297 |  |
| 34 | Ryse fee 4% | `=4%*G27` | 5.40 | This is booked in revenue right away |
| 35 | Total fees | `=SUM(G32:G34)` | 10.197 |  |
| 36 | Shipping fees | `=G28+G29` | 9.90 | Shipping paid out to hotel when funds received |
| 37 |  | `=G30-(G35+G36)` | 139.803 | Parked with Treasury |
| 38 | Redemption by customer | `=G25` | 150 |  |
| 39 | Settlement at the time of redemption | `=G37` | 139.803 | Every Week - after funds arrive from PSP |
| 41 | Refund options for hotels |  |  |  |
| 42 | Refund request (excluding shipping) | `=G30-(G32+G33+G36)` | 145.203 | Returned to the customers card less PSP fess and shipping costs |
| 43 | Refund request (Including shipped) | `=G30-(G32+G33)` | 155.103 | Returned to the customers card less PSP fess |
| 44 | Refund request (all) | `=G30` | 159.90 | Refund everything, hotel covers the PG fee |
| 45 |  |  |  | Ryse collects gateway fee from future payout |

### 7.5 Unlabelled working at the bottom of the sheet

The sheet does not say what these rows are for, so they are copied without interpretation.

| Row | B | C | D | E | E formula |
|---|---|---|---|---|---|
| 54 | Lunch Experience | 100 | 10 | 110 | `=C54+D54` |
| 55 | Cash | 100 |  | 100 | `=C55+D55` |
| 57 | At the time of avail |  |  |  |  |
| 58 |  | 90 | 0.10 | 99 | `=C58*D58+C58` |
| 59 | Cash |  |  | -100 |  |
| 61 |  | 90 | 0.10 | 99 | `=C61*D61+C61` |
| 62 | Cash |  |  | -100 |  |

Cell D54 is also a formula: `=C54*0.1`.

## 8. Contradictions and questions

These are places where the workbook disagrees with itself. Each one needs a decision, because a test can only follow one version. C1 to C7 change the money paid. C8 to C14 are smaller amounts, wording or sample data.

### C1. Ryse fee on complimentary vouchers

- **Sheet 1, block 3:** no Ryse fee, done by discounting the item to 0.
- **Sheets 3 and 4, row 12:** the formula charges 4% (20.00) and shows a payout of -20.00. The note beside it says "NO > Ryse Fee on COMP vouchers", and the -20.00 is in red.
- **Question:** is the correct fee 0 for complimentary vouchers?

### C2. Product refunds

The original payout for this item was 1,036.603 (row 3 has the same amounts).

- **Full refund, row 13:** the hotel is debited 1,109.90. Net of the original payout the hotel loses 73.297, which is the gateway fee (33.297) plus the Ryse fee (40.00). The note says "Ryse fee is not recovered from the hotel".
- **With shipment, row 14:** the label excludes only the gateway fee, but the formula also leaves out the Ryse fee. It also ignores the shipment gateway fee of 0.297. The result is -1,036.90. Excluding both gateway fees only gives -1,076.603. Excluding both gateway fees and the Ryse fee gives -1,036.603.
- **Item only, row 15:** the formula leaves out shipment, both gateway fees and the Ryse fee.
- **Question:** for each refund type, who bears the gateway fee and who bears the Ryse fee?

### C3. Voucher refunds

- Rows 16, 17 and 18 use one formula for three different refund types, so all three give +33.5118.
- The figure is positive, which in this column means a payment to the hotel. The note says the gateway fee is recovered from the hotel, which would be negative.
- "Held in Treasury" still shows +466.8182 on these refund rows, while the ledger shows a refund as a negative treasury amount.
- The hotel already received 10.67 for shipment (row 5), and no refund row takes it back.
- **Offline, row 19:** the payout is -(Ryse fee) = -40.00, although the note says the Ryse fee is not recovered from the hotel.
- **Question:** what should the hotel payout and treasury movement be for each voucher refund type?

### C4. Taking tax out of a tax-inclusive price

- **Sheet 5** takes 10% of the inclusive price: 99 gives tax of 9.90 and a price of 89.10; 150 gives 15.00 and 135.00.
- **Sheets 3 and 4** use base prices that match dividing by 1.1: 90.00 for 99, and 454.5455 for 500.
- Dividing by 1.1 gives 90.00 with tax of 9.00, and 136.3636 with tax of 13.6364. Adding 10% to those returns the original price; adding 10% to 89.10 gives 98.01.
- The Ryse fee changes too: 3.564 against 3.60 on the 99 item, and 5.40 against 5.4545 on the 150 item.
- **Question:** should inclusive prices be divided by 1.1?

### C5. Who pays the Ryse fee on a voucher, and when

- **Sheet 1** takes it from the hotel payout and leaves treasury whole. A 150 voucher holds 119.268 and the hotel line is -6.00.
- **Sheets 3, 4 and 5** take it from treasury. On the sheet 1 example that would hold 113.268.
- **The ledger** opens at 119.27, which matches sheet 1.
- **Question:** which one is right?

### C6. Voucher ledger balances after the first redemption

- Every redemption row restarts from 119.27, not from the previous closing balance. The payouts are right in total (19.8783 + 59.635 + 39.7567 = 119.27), but the closing balance is not. Row 5 shows 79.5133 left on a voucher with nothing remaining.
- Expiry takes 70/30 of the previous closing balance. That works in the examples, where at most one redemption came first. After two or more redemptions it would split too much.
- Using the running balance in the same formula would also be wrong: row 4 would pay 49.6958, not 59.635.
- **After reinstatement, row 23:** treasury is 99.3917 but the base value is still 150. Redeeming the remaining 125 would pay only 82.8264 and leave 16.5653 behind.
- **Question:** should the payout be redeemed amount / original value x original treasury amount, with a separate running balance? That fits all the redemption examples and avoids the leftover.

### C7. Gateway fee on voucher shipment

- **Sheet 5, tax exclusive:** B32 is 3% of the full 108.90, which already includes shipment. B33 then adds 3% of shipment again. The voucher part alone would be 2.97. This lowers treasury from 92.133 to 91.836, and lowers both partial refunds by 0.297 (95.436 against 95.733 for the same amounts as a product).
- **Sheet 5, tax inclusive:** G32 uses the voucher price only, so nothing is counted twice.
- **Both sides of sheet 5** take the shipment gateway fee from treasury. Sheets 3 and 4 take it from the hotel's shipment payout. For the same sales that rule holds 92.43 and 140.10, against 91.836 and 139.803.
- **Question:** is the shipment gateway fee paid from the hotel's shipment payout?

### C8. Shipment tax in inclusive pricing

- For a product (7.2), shipment tax is inside the 9.00 shipping price. For a voucher (7.4), it is added on top, so the customer pays 159.90 and not 159.00.
- G20 subtracts both the shipment and its tax, although the tax is already inside the shipment. It gives 94.86; subtracting shipment once gives 95.76. This cell is highlighted in red in the workbook.

### C9. "Subtotal Product balance" means two things

B14 has the fees taken off (92.133). G14 does not (97.20). So subtotal plus tax equals the hotel payout on the exclusive side only.

### C10. Splits that would fail with other inputs

- Sheet 1, F10 ignores any amount paid to the hotel (F9), and F23 ignores any voucher payment (F21). F35 is typed in. An order paid three ways would not split correctly.
- Column M uses shipment without tax in rows 16-18, but shipment with tax in the other two blocks.
- On sheets 3 and 4, rows 9-12 and 19-21 work out treasury from the item total, including shipment. Rows 3-8 and 16-18 use the item only. All current results are unaffected, because those rows are not paid through Ryse. Product rows 13-15 also use this version, and give 0 because they are not vouchers.

### C11. Expired amount appears twice

Each expiry has two rows, and both carry the full expired amount (125 and 125, or 150 and 150). Adding up column K would double the expired value.

### C12. IDs and repeated rows

- Rows 27-29 of the ledger reverse the expiry of VCH-3000 (rows 12-14), but are labelled VCH-9999.
- ORD-5 is used for both VCH-5555 and VCH-9999, and rows 17-20 repeat rows 8-11.
- On sheets 3 and 4, ORD-341 and ORD-342 each appear twice with different payment modes. ORD-009 and ORD-019 have refunds but no original order.
- The total of 1,057.6115 adds sample orders to alternative refunds of the same order, so it is not a real settlement figure.

### C13. Dates

Order dates are text in day/month/year (14/04/2026). Refund dates are real dates stored as 4 November and 4 December 2026. These were probably meant to be 11 and 12 April, but the workbook does not confirm it.

### C14. Text values with extra spaces

"Expired - Ryse " and "Pending " end with a space in the ledger, and so does the sheet name "Voucher Ledger ". Code comparing exact text could miss them.

## 9. Not covered by the workbook

- **Rounding:** no formula rounds. Cells only display 2 decimals, so where and how to round is not stated.
- **Repayd:** it is not mentioned. The gateway named is Stripe.
- **Currency:** only the $ sign is used. There is no currency code or conversion.
- **Tax rates:** only 10% and 0% appear. GST is not named.
- **Service charge:** stated as included in the price, with no separate calculation.
- **Voucher refund after part of it has been redeemed**, and refund of a product bought partly with a voucher.
- **Products paid offline** on sheets 3 and 4. All the offline examples there are vouchers. Sheet 1, block 2 does include a product.
- **Partial-quantity refunds, chargebacks, and failed or pending payments.**
- **Payout minimums and payout dates**, apart from the notes "Every Week - after funds arrive from PSP" and "Shipping paid out to hotel when funds received".

## 10. Appendix: every formula and result

Results are shown to at most 8 decimals.

### Pro-rated Item Split (152 formulas)

| Cell | Formula | Result |
|---|---|---|
| E3 | `=C3-D3` | 350 |
| F3 | `=10%*E3` | 35 |
| G3 | `=E3+F3` | 385 |
| I3 | `=H3*0.1` | 1 |
| J3 | `=H3+I3` | 11 |
| K3 | `=G3+J3` | 396 |
| L3 | `=(G3/$F$7%)*$F$10/100` | 315.58894231 |
| M3 | `=(J3/$F$7%)*$F$10/100` | 9.01682692 |
| N3 | `=(L3/$F$10%)*$F$11/100` | 9.46766827 |
| O3 | `=(M3/$F$10%)*$F$11/100` | 0.27050481 |
| P3 | `=E3*0.04` | 14 |
| Q3 | `=if(B3="Product", (L3+M3)-N3-O3-P3, M3-O3-P3)` | 300.86759615 |
| E4 | `=C4-D4` | 150 |
| G4 | `=E4+F4` | 150 |
| I4 | `=H4*0.1` | 0 |
| J4 | `=H4+I4` | 0 |
| K4 | `=G4+J4` | 150 |
| L4 | `=(G4/$F$7%)*$F$10/100` | 122.95673077 |
| M4 | `=(J4/$F$7%)*$F$10/100` | 0 |
| N4 | `=(L4/$F$10%)*$F$11/100` | 3.68870192 |
| O4 | `=(M4/$F$10%)*$F$11/100` | 0 |
| P4 | `=E4*0.04` | 6 |
| Q4 | `=if(B4="Product", (L4+M4)-N4-O4-P4, M4-O4-P4)` | -6 |
| R4 | `=L4-N4` | 119.26802885 |
| E5 | `=C5-D5` | 250 |
| F5 | `=10%*E5` | 25 |
| G5 | `=E5+F5` | 275 |
| I5 | `=H5*0.1` | 1 |
| J5 | `=H5+I5` | 11 |
| K5 | `=G5+J5` | 286 |
| L5 | `=(G5/$F$7%)*$F$10/100` | 225.42067308 |
| M5 | `=(J5/$F$7%)*$F$10/100` | 9.01682692 |
| N5 | `=(L5/$F$10%)*$F$11/100` | 6.76262019 |
| O5 | `=(M5/$F$10%)*$F$11/100` | 0.27050481 |
| P5 | `=E5*0.04` | 10 |
| Q5 | `=if(B5="Product", (L5+M5)-N5-O5-P5, M5-O5-P5)` | -1.25367788 |
| R5 | `=L5-N5` | 218.65805288 |
| E6 | `=SUM(E3:E5)` | 750 |
| F6 | `=SUM(F3:F5)` | 60 |
| G6 | `=SUM(G3:G5)` | 810 |
| H6 | `=SUM(H3:H5)` | 20 |
| I6 | `=SUM(I3:I5)` | 2 |
| J6 | `=SUM(J3:J5)` | 22 |
| K6 | `=SUM(K3:K5)` | 832 |
| L6 | `=SUM(L3:L5)` | 663.96634615 |
| M6 | `=SUM(M3:M5)` | 18.03365385 |
| N6 | `=SUM(N3:N5)` | 19.91899038 |
| O6 | `=SUM(O3:O5)` | 0.54100962 |
| P6 | `=SUM(P3:P5)` | 30 |
| Q6 | `=SUM(Q3:Q5)` | 293.61391827 |
| R6 | `=SUM(R3:R5)` | 337.92608173 |
| F7 | `=G6+J6` | 832 |
| F10 | `=F7-F8` | 682 |
| F11 | `=F10*0.03` | 20.46 |
| F12 | `=F7-F8-F9-F10` | 0 |
| E16 | `=C16-D16` | 350 |
| F16 | `=10%*E16` | 35 |
| G16 | `=E16+F16` | 385 |
| I16 | `=H16*0.1` | 1 |
| J16 | `=H16+I16` | 11 |
| K16 | `=G16+J16` | 396 |
| L16 | `=iferror((G16/$F$20%)*$F$23/100,0)` | 0 |
| M16 | `=iferror((H16/$F$20%)*$F$23/100,0)` | 0 |
| N16 | `=iferror((L16/$F$23%)*$F$24/100,0)` | 0 |
| O16 | `=iferror((M16/$F$23%)*$F$24/100,0)` | 0 |
| P16 | `=E16*0.04` | 14 |
| Q16 | `=if(B16="Product", (L16+M16)-N16-O16-P16, M16-O16-P16)` | -14 |
| R16 | `=L16-N16` | 0 |
| E17 | `=C17-D17` | 150 |
| G17 | `=E17+F17` | 150 |
| I17 | `=H17*0.1` | 0 |
| J17 | `=H17+I17` | 0 |
| K17 | `=G17+J17` | 150 |
| L17 | `=iferror((G17/$F$20%)*$F$23/100,0)` | 0 |
| M17 | `=iferror((H17/$F$20%)*$F$23/100,0)` | 0 |
| N17 | `=iferror((L17/$F$23%)*$F$24/100,0)` | 0 |
| O17 | `=iferror((M17/$F$23%)*$F$24/100,0)` | 0 |
| P17 | `=E17*0.04` | 6 |
| Q17 | `=if(B17="Product", (L17+M17)-N17-O17-P17, M17-O17-P17)` | -6 |
| R17 | `=L17-N17` | 0 |
| E18 | `=C18-D18` | 250 |
| F18 | `=10%*E18` | 25 |
| G18 | `=E18+F18` | 275 |
| I18 | `=H18*0.1` | 1 |
| J18 | `=H18+I18` | 11 |
| K18 | `=G18+J18` | 286 |
| L18 | `=iferror((G18/$F$20%)*$F$23/100,0)` | 0 |
| M18 | `=iferror((H18/$F$20%)*$F$23/100,0)` | 0 |
| N18 | `=iferror((L18/$F$23%)*$F$24/100,0)` | 0 |
| O18 | `=iferror((M18/$F$23%)*$F$24/100,0)` | 0 |
| P18 | `=E18*0.04` | 10 |
| Q18 | `=if(B18="Product", (L18+M18)-N18-O18-P18, M18-O18-P18)` | -10 |
| R18 | `=L18-N18` | 0 |
| E19 | `=SUM(E16:E18)` | 750 |
| F19 | `=SUM(F16:F18)` | 60 |
| G19 | `=SUM(G16:G18)` | 810 |
| H19 | `=SUM(H16:H18)` | 20 |
| I19 | `=SUM(I16:I18)` | 2 |
| J19 | `=SUM(J16:J18)` | 22 |
| K19 | `=SUM(K16:K18)` | 832 |
| L19 | `=SUM(L16:L18)` | 0 |
| M19 | `=SUM(M16:M18)` | 0 |
| N19 | `=SUM(N16:N18)` | 0 |
| O19 | `=SUM(O16:O18)` | 0 |
| P19 | `=SUM(P16:P18)` | 30 |
| Q19 | `=SUM(Q16:Q18)` | -30 |
| R19 | `=SUM(R16:R18)` | 0 |
| F20 | `=G19+J19` | 832 |
| F23 | `=F20-F22` | 0 |
| F24 | `=F23*0.03` | 0 |
| F25 | `=F20-F21-F22-F23` | 0 |
| E29 | `=C29-D29` | 0 |
| G29 | `=E29+F29` | 0 |
| I29 | `=H29*0.1` | 0 |
| J29 | `=H29+I29` | 0 |
| K29 | `=G29+J29` | 0 |
| L29 | `=iferror((G29/$F32%)*$F35/100,0)` | 0 |
| M29 | `=iferror((J29/$F$32%)*$F$35/100,0)` | 0 |
| N29 | `=iferror((L29/$F$35%)*$F$36/100,0)` | 0 |
| O29 | `=iferror((M29/$F$35%)*$F$36/100,0)` | 0 |
| P29 | `=E29*0.04` | 0 |
| Q29 | `=if(B29="Product", (L29+M29)-N29-O29-P29, M29-O29-P29)` | 0 |
| R29 | `=L29-N29` | 0 |
| E30 | `=C30-D30` | 0 |
| F30 | `=10%*E30` | 0 |
| G30 | `=E30+F30` | 0 |
| I30 | `=H30*0.1` | 1 |
| J30 | `=H30+I30` | 11 |
| K30 | `=G30+J30` | 11 |
| L30 | `=iferror((G30/$F32%)*$F35/100,0)` | 0 |
| M30 | `=iferror((J30/$F$32%)*$F$35/100,0)` | 11 |
| N30 | `=iferror((L30/$F$35%)*$F$36/100,0)` | 0 |
| O30 | `=iferror((M30/$F$35%)*$F$36/100,0)` | 0.33 |
| P30 | `=E30*0.04` | 0 |
| Q30 | `=if(B30="Product", (L30+M30)-N30-O30-P30, M30-O30-P30)` | 10.67 |
| E31 | `=SUM(E29:E30)` | 0 |
| F31 | `=SUM(F29:F30)` | 0 |
| G31 | `=SUM(G29:G30)` | 0 |
| H31 | `=SUM(H29:H30)` | 10 |
| I31 | `=SUM(I29:I30)` | 1 |
| J31 | `=SUM(J29:J30)` | 11 |
| K31 | `=SUM(K29:K30)` | 11 |
| L31 | `=SUM(L29:L30)` | 0 |
| M31 | `=SUM(M29:M30)` | 11 |
| N31 | `=SUM(N29:N30)` | 0 |
| O31 | `=SUM(O29:O30)` | 0.33 |
| P31 | `=SUM(P29:P30)` | 0 |
| Q31 | `=SUM(Q29:Q30)` | 10.67 |
| R31 | `=SUM(R29:R30)` | 0 |
| F32 | `=G31+J31` | 11 |
| F36 | `=F35*0.03` | 0.33 |
| F37 | `=F32-F33-F34-F35` | 0 |

### Voucher Ledger (104 formulas)

| Cell | Formula | Result |
|---|---|---|
| I2 | `=G2` | 150 |
| L2 | `=I2-J2-K2` | 150 |
| M2 | `=((J2)/G2)*H2` | 0 |
| N2 | `=H2-M2` | 119.27 |
| L3 | `=I3-J3-K3` | 125 |
| M3 | `=((J3)/G3)*H3` | 19.87833333 |
| N3 | `=H3-M3` | 99.39166667 |
| I4 | `=L3` | 125 |
| L4 | `=I4-J4-K4` | 50 |
| M4 | `=((J4)/G4)*H4` | 59.635 |
| N4 | `=H4-M4` | 59.635 |
| I5 | `=L4` | 50 |
| L5 | `=I5-J5-K5` | 0 |
| M5 | `=((J5)/G5)*H5` | 39.75666667 |
| N5 | `=H5-M5` | 79.51333333 |
| I6 | `=G6` | 150 |
| L6 | `=I6-J6-K6` | 150 |
| M6 | `=((J6)/G6)*H6` | 0 |
| N6 | `=H6-M6` | 119.27 |
| L7 | `=I7-J7-K7` | 100 |
| M7 | `=((J7)/G7)*H7` | 39.75666667 |
| N7 | `=H7-M7` | 79.51333333 |
| I8 | `=G8` | 150 |
| L8 | `=I8-J8-K8` | 150 |
| M8 | `=((J8)/G8)*H8` | 0 |
| N8 | `=H8-M8` | 119.27 |
| H9 | `=N8` | 119.27 |
| I9 | `=L8` | 150 |
| L9 | `=I9-J9-K9` | 125 |
| M9 | `=((J9)/G9)*H9` | 19.87833333 |
| N9 | `=H9-M9` | 99.39166667 |
| H10 | `=N9*0.7` | 69.57416667 |
| I10 | `=L9` | 125 |
| K10 | `=I10` | 125 |
| L10 | `=I10-J10-K10` | 0 |
| M10 | `=H10` | 69.57416667 |
| N10 | `=H10-M10` | 0 |
| H11 | `=N9*0.3` | 29.8175 |
| K11 | `=I11` | 125 |
| L11 | `=I11-J11-K11` | 0 |
| M11 | `=H11` | 29.8175 |
| N11 | `=H11-M11` | 0 |
| I12 | `=G12` | 150 |
| L12 | `=I12-J12-K12` | 150 |
| M12 | `=((J12)/G12)*H12` | 0 |
| N12 | `=H12-M12` | 119.27 |
| H13 | `=N12*0.7` | 83.489 |
| L13 | `=I13-J13-K13` | 0 |
| M13 | `=H13` | 83.489 |
| N13 | `=H13-M13` | 0 |
| H14 | `=N12*0.3` | 35.781 |
| L14 | `=I14-J14-K14` | 0 |
| M14 | `=H14` | 35.781 |
| N14 | `=H14-M14` | 0 |
| L15 | `=I15-J15-K15` | 0 |
| M15 | `=((J15)/G15)*H15` | 0 |
| N15 | `=H15-M15` | -119.27 |
| I16 | `=G16` | 150 |
| L16 | `=I16-J16-K16` | 150 |
| M16 | `=((J16)/G16)*H16` | 0 |
| N16 | `=H16-M16` | 0 |
| I17 | `=G17` | 150 |
| L17 | `=I17-J17-K17` | 150 |
| M17 | `=((J17)/G17)*H17` | 0 |
| N17 | `=H17-M17` | 119.27 |
| H18 | `=N17` | 119.27 |
| I18 | `=L17` | 150 |
| L18 | `=I18-J18-K18` | 125 |
| M18 | `=((J18)/G18)*H18` | 19.87833333 |
| N18 | `=H18-M18` | 99.39166667 |
| H19 | `=N18*0.7` | 69.57416667 |
| I19 | `=L18` | 125 |
| K19 | `=I19` | 125 |
| L19 | `=I19-J19-K19` | 0 |
| M19 | `=H19` | 69.57416667 |
| N19 | `=H19-M19` | 0 |
| H20 | `=N18*0.3` | 29.8175 |
| K20 | `=I20` | 125 |
| L20 | `=I20-J20-K20` | 0 |
| M20 | `=H20` | 29.8175 |
| N20 | `=H20-M20` | 0 |
| G23 | `=G10` | 150 |
| H23 | `=H10+H11` | 99.39166667 |
| L23 | `=I23-J23-K23` | 125 |
| M23 | `=((J23)/G23)*H23` | 0 |
| N23 | `=H23-M23` | 99.39166667 |
| H24 | `=-M10` | -69.57416667 |
| M24 | `=H24` | -69.57416667 |
| N24 | `=H24-M24` | 0 |
| H25 | `=-M11` | -29.8175 |
| M25 | `=H25` | -29.8175 |
| N25 | `=H25-M25` | 0 |
| G27 | `=G12` | 150 |
| H27 | `=sum(H13:H14)` | 119.27 |
| I27 | `=I13` | 150 |
| L27 | `=I27-J27-K27` | 150 |
| M27 | `=((J27)/G27)*H27` | 0 |
| N27 | `=H27-M27` | 119.27 |
| H28 | `=-H13` | -83.489 |
| M28 | `=H28` | -83.489 |
| N28 | `=H28-M28` | 0 |
| H29 | `=-H14` | -35.781 |
| M29 | `=H29` | -35.781 |
| N29 | `=H29-M29` | 0 |

### Hotel Order - Item Report (227 formulas)

| Cell | Formula | Result |
|---|---|---|
| G3 | `=F3*0.1` | 100 |
| H3 | `=F3+G3` | 1,100 |
| J3 | `=I3*0.1` | 0.90 |
| K3 | `=I3+J3` | 9.90 |
| L3 | `=K3+H3` | 1,109.90 |
| N3 | `=P3+Q3` | 33.297 |
| O3 | `=if(M3="Ryse",L3,0)` | 1,109.90 |
| P3 | `=if(M3="Ryse",H3*0.03,0)` | 33 |
| Q3 | `=IF(M3="Ryse",K3*0.03,0)` | 0.297 |
| R3 | `=F3*0.04` | 40 |
| S3 | `=if(E3 = "Voucher",H3-P3-R3,0)` | 0 |
| T3 | `=O3-P3-R3-Q3-S3` | 1,036.603 |
| G4 | `=F4*0.1` | 9 |
| H4 | `=F4+G4` | 99 |
| J4 | `=I4*0.1` | 0.90 |
| K4 | `=I4+J4` | 9.90 |
| L4 | `=K4+H4` | 108.90 |
| N4 | `=P4+Q4` | 3.267 |
| O4 | `=if(M4="Ryse",L4,0)` | 108.90 |
| P4 | `=if(M4="Ryse",H4*0.03,0)` | 2.97 |
| Q4 | `=IF(M4="Ryse",K4*0.03,0)` | 0.297 |
| R4 | `=F4*0.04` | 3.60 |
| S4 | `=if(E4 = "Voucher",H4-P4-R4,0)` | 0 |
| T4 | `=O4-P4-R4-Q4-S4` | 102.033 |
| G5 | `=F5*0.1` | 45.45454545 |
| H5 | `=F5+G5` | 500 |
| J5 | `=I5*0.1` | 1 |
| K5 | `=I5+J5` | 11 |
| L5 | `=K5+H5` | 511 |
| N5 | `=P5+Q5` | 15.33 |
| O5 | `=if(M5="Ryse",L5,0)` | 511 |
| P5 | `=if(M5="Ryse",H5*0.03,0)` | 15 |
| Q5 | `=IF(M5="Ryse",K5*0.03,0)` | 0.33 |
| R5 | `=F5*0.04` | 18.18181818 |
| S5 | `=if(E5 = "Voucher",H5-P5-R5,0)` | 466.81818182 |
| T5 | `=O5-P5-R5-Q5-S5` | 10.67 |
| G6 | `=F6*0.1` | 300 |
| H6 | `=F6+G6` | 3,300 |
| J6 | `=I6*0.1` | 0.90 |
| K6 | `=I6+J6` | 9.90 |
| L6 | `=K6+H6` | 3,309.90 |
| N6 | `=P6+Q6` | 99.297 |
| O6 | `=if(M6="Ryse",L6,0)` | 3,309.90 |
| P6 | `=if(M6="Ryse",H6*0.03,0)` | 99 |
| Q6 | `=IF(M6="Ryse",K6*0.03,0)` | 0.297 |
| R6 | `=F6*0.04` | 120 |
| S6 | `=if(E6 = "Voucher",H6-P6-R6,0)` | 0 |
| T6 | `=O6-P6-R6-Q6-S6` | 3,090.603 |
| G7 | `=F7*0` | 0 |
| H7 | `=F7+G7` | 500 |
| J7 | `=I7*0.1` | 1 |
| K7 | `=I7+J7` | 11 |
| L7 | `=K7+H7` | 511 |
| N7 | `=P7+Q7` | 15.33 |
| O7 | `=if(M7="Ryse",L7,0)` | 511 |
| P7 | `=if(M7="Ryse",H7*0.03,0)` | 15 |
| Q7 | `=IF(M7="Ryse",K7*0.03,0)` | 0.33 |
| R7 | `=F7*0.04` | 20 |
| S7 | `=if(E7 = "Voucher",F7-P7-R7,0)` | 465 |
| T7 | `=O7-P7-R7-Q7-S7` | 10.67 |
| G8 | `=F8*0` | 0 |
| H8 | `=F8+G8` | 500 |
| J8 | `=I8*0.1` | 0 |
| K8 | `=I8+J8` | 0 |
| L8 | `=K8+H8` | 500 |
| N8 | `=P8+Q8` | 15 |
| O8 | `=if(M8="Ryse",L8,0)` | 500 |
| P8 | `=if(M8="Ryse",H8*0.03,0)` | 15 |
| Q8 | `=IF(M8="Ryse",K8*0.03,0)` | 0 |
| R8 | `=F8*0.04` | 20 |
| S8 | `=if(E8 = "Voucher",F8-P8-R8,0)` | 465 |
| T8 | `=O8-P8-R8-Q8-S8` | 0 |
| G9 | `=F9*0.1` | 50 |
| H9 | `=F9+G9` | 550 |
| J9 | `=I9*0.1` | 0 |
| K9 | `=I9+J9` | 0 |
| L9 | `=K9+H9` | 550 |
| N9 | `=P9+Q9` | 0 |
| O9 | `=if(M9="Ryse",L9,0)` | 0 |
| P9 | `=if(M9="Ryse",H9*0.03,0)` | 0 |
| Q9 | `=IF(M9="Ryse",K9*0.03,0)` | 0 |
| R9 | `=F9*0.04` | 20 |
| S9 | `=if(M9="Ryse",if(E9 = "Voucher",O9-P9-R9,0),0)` | 0 |
| T9 | `=O9-P9-R9-Q9-S9` | -20 |
| G10 | `=F10*0` | 0 |
| H10 | `=F10+G10` | 500 |
| J10 | `=I10*0.1` | 0 |
| K10 | `=I10+J10` | 0 |
| L10 | `=K10+H10` | 500 |
| N10 | `=P10+Q10` | 0 |
| O10 | `=if(M10="Ryse",L10,0)` | 0 |
| P10 | `=if(M10="Ryse",H10*0.03,0)` | 0 |
| Q10 | `=IF(M10="Ryse",K10*0.03,0)` | 0 |
| R10 | `=F10*0.04` | 20 |
| S10 | `=if(M10="Ryse",if(E10 = "Voucher",O10-P10-R10,0),0)` | 0 |
| T10 | `=O10-P10-R10-Q10-S10` | -20 |
| G11 | `=F11*0.1` | 50 |
| H11 | `=F11+G11` | 550 |
| J11 | `=I11*0.1` | 0 |
| K11 | `=I11+J11` | 0 |
| L11 | `=K11+H11` | 550 |
| N11 | `=P11+Q11` | 0 |
| O11 | `=if(M11="Ryse",L11,0)` | 0 |
| P11 | `=if(M11="Ryse",H11*0.03,0)` | 0 |
| Q11 | `=IF(M11="Ryse",K11*0.03,0)` | 0 |
| R11 | `=F11*0.04` | 20 |
| S11 | `=if(M11="Ryse",if(E11 = "Voucher",O11-P11-R11,0),0)` | 0 |
| T11 | `=O11-P11-R11-Q11-S11` | -20 |
| G12 | `=F12*0.1` | 50 |
| H12 | `=F12+G12` | 550 |
| J12 | `=I12*0.1` | 0 |
| K12 | `=I12+J12` | 0 |
| L12 | `=K12+H12` | 550 |
| N12 | `=P12+Q12` | 0 |
| O12 | `=if(M12="Ryse",L12,0)` | 0 |
| P12 | `=if(M12="Ryse",H12*0.03,0)` | 0 |
| Q12 | `=IF(M12="Ryse",K12*0.03,0)` | 0 |
| R12 | `=F12*0.04` | 20 |
| S12 | `=if(M12="Ryse",if(E12 = "Voucher",O12-P12-R12,0),0)` | 0 |
| T12 | `=O12-P12-R12-Q12-S12` | -20 |
| G13 | `=F13*0.1` | 100 |
| H13 | `=F13+G13` | 1,100 |
| J13 | `=I13*0.1` | 0.90 |
| K13 | `=I13+J13` | 9.90 |
| L13 | `=K13+H13` | 1,109.90 |
| N13 | `=P13+Q13` | 33.297 |
| O13 | `=if(M13="Ryse",L13,0)` | 1,109.90 |
| P13 | `=if(M13="Ryse",H13*0.03,0)` | 33 |
| Q13 | `=IF(M13="Ryse",K13*0.03,0)` | 0.297 |
| R13 | `=F13*0.04` | 40 |
| S13 | `=if(M13="Ryse",if(E13 = "Voucher",O13-P13-R13,0),0)` | 0 |
| T13 | `=-(O13)` | -1,109.90 |
| G14 | `=F14*0.1` | 100 |
| H14 | `=F14+G14` | 1,100 |
| J14 | `=I14*0.1` | 0.90 |
| K14 | `=I14+J14` | 9.90 |
| L14 | `=K14+H14` | 1,109.90 |
| N14 | `=P14+Q14` | 33.297 |
| O14 | `=if(M14="Ryse",L14,0)` | 1,109.90 |
| P14 | `=if(M14="Ryse",H14*0.03,0)` | 33 |
| Q14 | `=IF(M14="Ryse",K14*0.03,0)` | 0.297 |
| R14 | `=F14*0.04` | 40 |
| S14 | `=if(M14="Ryse",if(E14 = "Voucher",O14-P14-R14,0),0)` | 0 |
| T14 | `=-(O14-P14-R14)` | -1,036.90 |
| G15 | `=F15*0.1` | 100 |
| H15 | `=F15+G15` | 1,100 |
| J15 | `=I15*0.1` | 0.90 |
| K15 | `=I15+J15` | 9.90 |
| L15 | `=K15+H15` | 1,109.90 |
| N15 | `=P15+Q15` | 33.297 |
| O15 | `=if(M15="Ryse",L15,0)` | 1,109.90 |
| P15 | `=if(M15="Ryse",H15*0.03,0)` | 33 |
| Q15 | `=IF(M15="Ryse",K15*0.03,0)` | 0.297 |
| R15 | `=F15*0.04` | 40 |
| S15 | `=if(M15="Ryse",if(E15 = "Voucher",O15-P15-R15,0),0)` | 0 |
| T15 | `=-(O15-K15-P15-R15-Q15)` | -1,026.703 |
| G16 | `=F16*0.1` | 45.45454545 |
| H16 | `=F16+G16` | 500 |
| J16 | `=I16*0.1` | 1 |
| K16 | `=I16+J16` | 11 |
| L16 | `=K16+H16` | 511 |
| N16 | `=P16+Q16` | 15.33 |
| O16 | `=if(M16="Ryse",L16,0)` | 511 |
| P16 | `=if(M16="Ryse",H16*0.03,0)` | 15 |
| Q16 | `=IF(M16="Ryse",K16*0.03,0)` | 0.33 |
| R16 | `=F16*0.04` | 18.18181818 |
| S16 | `=if(E16 = "Voucher",H16-P16-R16,0)` | 466.81818182 |
| T16 | `=P16+Q16+R16` | 33.51181818 |
| G17 | `=F17*0.1` | 45.45454545 |
| H17 | `=F17+G17` | 500 |
| J17 | `=I17*0.1` | 1 |
| K17 | `=I17+J17` | 11 |
| L17 | `=K17+H17` | 511 |
| N17 | `=P17+Q17` | 15.33 |
| O17 | `=if(M17="Ryse",L17,0)` | 511 |
| P17 | `=if(M17="Ryse",H17*0.03,0)` | 15 |
| Q17 | `=IF(M17="Ryse",K17*0.03,0)` | 0.33 |
| R17 | `=F17*0.04` | 18.18181818 |
| S17 | `=if(E17 = "Voucher",H17-P17-R17,0)` | 466.81818182 |
| T17 | `=P17+Q17+R17` | 33.51181818 |
| G18 | `=F18*0.1` | 45.45454545 |
| H18 | `=F18+G18` | 500 |
| J18 | `=I18*0.1` | 1 |
| K18 | `=I18+J18` | 11 |
| L18 | `=K18+H18` | 511 |
| N18 | `=P18+Q18` | 15.33 |
| O18 | `=if(M18="Ryse",L18,0)` | 511 |
| P18 | `=if(M18="Ryse",H18*0.03,0)` | 15 |
| Q18 | `=IF(M18="Ryse",K18*0.03,0)` | 0.33 |
| R18 | `=F18*0.04` | 18.18181818 |
| S18 | `=if(E18 = "Voucher",H18-P18-R18,0)` | 466.81818182 |
| T18 | `=P18+Q18+R18` | 33.51181818 |
| G19 | `=F19*0.1` | 100 |
| H19 | `=F19+G19` | 1,100 |
| J19 | `=I19*0.1` | 0.90 |
| K19 | `=I19+J19` | 9.90 |
| L19 | `=K19+H19` | 1,109.90 |
| N19 | `=P19+Q19` | 0 |
| O19 | `=if(M19="Ryse",L19,0)` | 0 |
| P19 | `=if(M19="Ryse",H19*0.03,0)` | 0 |
| Q19 | `=IF(M19="Ryse",K19*0.03,0)` | 0 |
| R19 | `=F19*0.04` | 40 |
| S19 | `=if(M19="Ryse",if(E19 = "Voucher",O19-P19-R19,0),0)` | 0 |
| T19 | `=-(R19)` | -40 |
| G20 | `=F20*0.1` | 100 |
| H20 | `=F20+G20` | 1,100 |
| J20 | `=I20*0.1` | 0.90 |
| K20 | `=I20+J20` | 9.90 |
| L20 | `=K20+H20` | 1,109.90 |
| N20 | `=P20+Q20` | 0 |
| O20 | `=if(M20="Ryse",L20,0)` | 0 |
| P20 | `=if(M20="Ryse",H20*0.03,0)` | 0 |
| Q20 | `=IF(M20="Ryse",K20*0.03,0)` | 0 |
| R20 | `=F20*0.04` | 40 |
| S20 | `=if(M20="Ryse",if(E20 = "Voucher",O20-P20-R20,0),0)` | 0 |
| G21 | `=F21*0.1` | 100 |
| H21 | `=F21+G21` | 1,100 |
| J21 | `=I21*0.1` | 0.90 |
| K21 | `=I21+J21` | 9.90 |
| L21 | `=K21+H21` | 1,109.90 |
| N21 | `=P21+Q21` | 0 |
| O21 | `=if(M21="Ryse",L21,0)` | 0 |
| P21 | `=if(M21="Ryse",H21*0.03,0)` | 0 |
| Q21 | `=IF(M21="Ryse",K21*0.03,0)` | 0 |
| R21 | `=F21*0.04` | 40 |
| S21 | `=if(M21="Ryse",if(E21 = "Voucher",O21-P21-R21,0),0)` | 0 |
| T22 | `=SUM(T3:T21)` | 1,057.61145455 |

### Ryse Order - Item Report (208 formulas)

| Cell | Formula | Result |
|---|---|---|
| G3 | `=F3*0.1` | 100 |
| H3 | `=F3+G3` | 1,100 |
| J3 | `=I3*0.1` | 0.90 |
| K3 | `=I3+J3` | 9.90 |
| L3 | `=K3+H3` | 1,109.90 |
| N3 | `=if(M3="Ryse",L3,0)` | 1,109.90 |
| O3 | `=if(M3="Ryse",H3*0.03,0)` | 33 |
| P3 | `=IF(M3="Ryse",K3*0.03,0)` | 0.297 |
| Q3 | `=F3*0.04` | 40 |
| R3 | `=if(E3 = "Voucher",H3-O3-Q3,0)` | 0 |
| S3 | `=N3-O3-Q3-P3-R3` | 1,036.603 |
| G4 | `=F4*0.1` | 9 |
| H4 | `=F4+G4` | 99 |
| J4 | `=I4*0.1` | 0.90 |
| K4 | `=I4+J4` | 9.90 |
| L4 | `=K4+H4` | 108.90 |
| N4 | `=if(M4="Ryse",L4,0)` | 108.90 |
| O4 | `=if(M4="Ryse",H4*0.03,0)` | 2.97 |
| P4 | `=IF(M4="Ryse",K4*0.03,0)` | 0.297 |
| Q4 | `=F4*0.04` | 3.60 |
| R4 | `=if(E4 = "Voucher",H4-O4-Q4,0)` | 0 |
| S4 | `=N4-O4-Q4-P4-R4` | 102.033 |
| G5 | `=F5*0.1` | 45.45454545 |
| H5 | `=F5+G5` | 500 |
| J5 | `=I5*0.1` | 1 |
| K5 | `=I5+J5` | 11 |
| L5 | `=K5+H5` | 511 |
| N5 | `=if(M5="Ryse",L5,0)` | 511 |
| O5 | `=if(M5="Ryse",H5*0.03,0)` | 15 |
| P5 | `=IF(M5="Ryse",K5*0.03,0)` | 0.33 |
| Q5 | `=F5*0.04` | 18.18181818 |
| R5 | `=if(E5 = "Voucher",H5-O5-Q5,0)` | 466.81818182 |
| S5 | `=N5-O5-Q5-P5-R5` | 10.67 |
| G6 | `=F6*0.1` | 300 |
| H6 | `=F6+G6` | 3,300 |
| J6 | `=I6*0.1` | 0.90 |
| K6 | `=I6+J6` | 9.90 |
| L6 | `=K6+H6` | 3,309.90 |
| N6 | `=if(M6="Ryse",L6,0)` | 3,309.90 |
| O6 | `=if(M6="Ryse",H6*0.03,0)` | 99 |
| P6 | `=IF(M6="Ryse",K6*0.03,0)` | 0.297 |
| Q6 | `=F6*0.04` | 120 |
| R6 | `=if(E6 = "Voucher",H6-O6-Q6,0)` | 0 |
| S6 | `=N6-O6-Q6-P6-R6` | 3,090.603 |
| G7 | `=F7*0` | 0 |
| H7 | `=F7+G7` | 500 |
| J7 | `=I7*0.1` | 1 |
| K7 | `=I7+J7` | 11 |
| L7 | `=K7+H7` | 511 |
| N7 | `=if(M7="Ryse",L7,0)` | 511 |
| O7 | `=if(M7="Ryse",H7*0.03,0)` | 15 |
| P7 | `=IF(M7="Ryse",K7*0.03,0)` | 0.33 |
| Q7 | `=F7*0.04` | 20 |
| R7 | `=if(E7 = "Voucher",F7-O7-Q7,0)` | 465 |
| S7 | `=N7-O7-Q7-P7-R7` | 10.67 |
| G8 | `=F8*0` | 0 |
| H8 | `=F8+G8` | 500 |
| J8 | `=I8*0.1` | 0 |
| K8 | `=I8+J8` | 0 |
| L8 | `=K8+H8` | 500 |
| N8 | `=if(M8="Ryse",L8,0)` | 500 |
| O8 | `=if(M8="Ryse",H8*0.03,0)` | 15 |
| P8 | `=IF(M8="Ryse",K8*0.03,0)` | 0 |
| Q8 | `=F8*0.04` | 20 |
| R8 | `=if(E8 = "Voucher",F8-O8-Q8,0)` | 465 |
| S8 | `=N8-O8-Q8-P8-R8` | 0 |
| G9 | `=F9*0.1` | 50 |
| H9 | `=F9+G9` | 550 |
| J9 | `=I9*0.1` | 0 |
| K9 | `=I9+J9` | 0 |
| L9 | `=K9+H9` | 550 |
| N9 | `=if(M9="Ryse",L9,0)` | 0 |
| O9 | `=if(M9="Ryse",H9*0.03,0)` | 0 |
| P9 | `=IF(M9="Ryse",K9*0.03,0)` | 0 |
| Q9 | `=F9*0.04` | 20 |
| R9 | `=if(M9="Ryse",if(E9 = "Voucher",N9-O9-Q9,0),0)` | 0 |
| S9 | `=N9-O9-Q9-P9-R9` | -20 |
| G10 | `=F10*0` | 0 |
| H10 | `=F10+G10` | 500 |
| J10 | `=I10*0.1` | 0 |
| K10 | `=I10+J10` | 0 |
| L10 | `=K10+H10` | 500 |
| N10 | `=if(M10="Ryse",L10,0)` | 0 |
| O10 | `=if(M10="Ryse",H10*0.03,0)` | 0 |
| P10 | `=IF(M10="Ryse",K10*0.03,0)` | 0 |
| Q10 | `=F10*0.04` | 20 |
| R10 | `=if(M10="Ryse",if(E10 = "Voucher",N10-O10-Q10,0),0)` | 0 |
| S10 | `=N10-O10-Q10-P10-R10` | -20 |
| G11 | `=F11*0.1` | 50 |
| H11 | `=F11+G11` | 550 |
| J11 | `=I11*0.1` | 0 |
| K11 | `=I11+J11` | 0 |
| L11 | `=K11+H11` | 550 |
| N11 | `=if(M11="Ryse",L11,0)` | 0 |
| O11 | `=if(M11="Ryse",H11*0.03,0)` | 0 |
| P11 | `=IF(M11="Ryse",K11*0.03,0)` | 0 |
| Q11 | `=F11*0.04` | 20 |
| R11 | `=if(M11="Ryse",if(E11 = "Voucher",N11-O11-Q11,0),0)` | 0 |
| S11 | `=N11-O11-Q11-P11-R11` | -20 |
| G12 | `=F12*0.1` | 50 |
| H12 | `=F12+G12` | 550 |
| J12 | `=I12*0.1` | 0 |
| K12 | `=I12+J12` | 0 |
| L12 | `=K12+H12` | 550 |
| N12 | `=if(M12="Ryse",L12,0)` | 0 |
| O12 | `=if(M12="Ryse",H12*0.03,0)` | 0 |
| P12 | `=IF(M12="Ryse",K12*0.03,0)` | 0 |
| Q12 | `=F12*0.04` | 20 |
| R12 | `=if(M12="Ryse",if(E12 = "Voucher",N12-O12-Q12,0),0)` | 0 |
| S12 | `=N12-O12-Q12-P12-R12` | -20 |
| G13 | `=F13*0.1` | 100 |
| H13 | `=F13+G13` | 1,100 |
| J13 | `=I13*0.1` | 0.90 |
| K13 | `=I13+J13` | 9.90 |
| L13 | `=K13+H13` | 1,109.90 |
| N13 | `=if(M13="Ryse",L13,0)` | 1,109.90 |
| O13 | `=if(M13="Ryse",H13*0.03,0)` | 33 |
| P13 | `=IF(M13="Ryse",K13*0.03,0)` | 0.297 |
| Q13 | `=F13*0.04` | 40 |
| R13 | `=if(M13="Ryse",if(E13 = "Voucher",N13-O13-Q13,0),0)` | 0 |
| S13 | `=-(N13)` | -1,109.90 |
| G14 | `=F14*0.1` | 100 |
| H14 | `=F14+G14` | 1,100 |
| J14 | `=I14*0.1` | 0.90 |
| K14 | `=I14+J14` | 9.90 |
| L14 | `=K14+H14` | 1,109.90 |
| N14 | `=if(M14="Ryse",L14,0)` | 1,109.90 |
| O14 | `=if(M14="Ryse",H14*0.03,0)` | 33 |
| P14 | `=IF(M14="Ryse",K14*0.03,0)` | 0.297 |
| Q14 | `=F14*0.04` | 40 |
| R14 | `=if(M14="Ryse",if(E14 = "Voucher",N14-O14-Q14,0),0)` | 0 |
| S14 | `=-(N14-O14-Q14)` | -1,036.90 |
| G15 | `=F15*0.1` | 100 |
| H15 | `=F15+G15` | 1,100 |
| J15 | `=I15*0.1` | 0.90 |
| K15 | `=I15+J15` | 9.90 |
| L15 | `=K15+H15` | 1,109.90 |
| N15 | `=if(M15="Ryse",L15,0)` | 1,109.90 |
| O15 | `=if(M15="Ryse",H15*0.03,0)` | 33 |
| P15 | `=IF(M15="Ryse",K15*0.03,0)` | 0.297 |
| Q15 | `=F15*0.04` | 40 |
| R15 | `=if(M15="Ryse",if(E15 = "Voucher",N15-O15-Q15,0),0)` | 0 |
| S15 | `=-(N15-K15-O15-Q15-P15)` | -1,026.703 |
| G16 | `=F16*0.1` | 45.45454545 |
| H16 | `=F16+G16` | 500 |
| J16 | `=I16*0.1` | 1 |
| K16 | `=I16+J16` | 11 |
| L16 | `=K16+H16` | 511 |
| N16 | `=if(M16="Ryse",L16,0)` | 511 |
| O16 | `=if(M16="Ryse",H16*0.03,0)` | 15 |
| P16 | `=IF(M16="Ryse",K16*0.03,0)` | 0.33 |
| Q16 | `=F16*0.04` | 18.18181818 |
| R16 | `=if(E16 = "Voucher",H16-O16-Q16,0)` | 466.81818182 |
| S16 | `=O16+P16+Q16` | 33.51181818 |
| G17 | `=F17*0.1` | 45.45454545 |
| H17 | `=F17+G17` | 500 |
| J17 | `=I17*0.1` | 1 |
| K17 | `=I17+J17` | 11 |
| L17 | `=K17+H17` | 511 |
| N17 | `=if(M17="Ryse",L17,0)` | 511 |
| O17 | `=if(M17="Ryse",H17*0.03,0)` | 15 |
| P17 | `=IF(M17="Ryse",K17*0.03,0)` | 0.33 |
| Q17 | `=F17*0.04` | 18.18181818 |
| R17 | `=if(E17 = "Voucher",H17-O17-Q17,0)` | 466.81818182 |
| S17 | `=O17+P17+Q17` | 33.51181818 |
| G18 | `=F18*0.1` | 45.45454545 |
| H18 | `=F18+G18` | 500 |
| J18 | `=I18*0.1` | 1 |
| K18 | `=I18+J18` | 11 |
| L18 | `=K18+H18` | 511 |
| N18 | `=if(M18="Ryse",L18,0)` | 511 |
| O18 | `=if(M18="Ryse",H18*0.03,0)` | 15 |
| P18 | `=IF(M18="Ryse",K18*0.03,0)` | 0.33 |
| Q18 | `=F18*0.04` | 18.18181818 |
| R18 | `=if(E18 = "Voucher",H18-O18-Q18,0)` | 466.81818182 |
| S18 | `=O18+P18+Q18` | 33.51181818 |
| G19 | `=F19*0.1` | 100 |
| H19 | `=F19+G19` | 1,100 |
| J19 | `=I19*0.1` | 0.90 |
| K19 | `=I19+J19` | 9.90 |
| L19 | `=K19+H19` | 1,109.90 |
| N19 | `=if(M19="Ryse",L19,0)` | 0 |
| O19 | `=if(M19="Ryse",H19*0.03,0)` | 0 |
| P19 | `=IF(M19="Ryse",K19*0.03,0)` | 0 |
| Q19 | `=F19*0.04` | 40 |
| R19 | `=if(M19="Ryse",if(E19 = "Voucher",N19-O19-Q19,0),0)` | 0 |
| S19 | `=-(Q19)` | -40 |
| G20 | `=F20*0.1` | 100 |
| H20 | `=F20+G20` | 1,100 |
| J20 | `=I20*0.1` | 0.90 |
| K20 | `=I20+J20` | 9.90 |
| L20 | `=K20+H20` | 1,109.90 |
| N20 | `=if(M20="Ryse",L20,0)` | 0 |
| O20 | `=if(M20="Ryse",H20*0.03,0)` | 0 |
| P20 | `=IF(M20="Ryse",K20*0.03,0)` | 0 |
| Q20 | `=F20*0.04` | 40 |
| R20 | `=if(M20="Ryse",if(E20 = "Voucher",N20-O20-Q20,0),0)` | 0 |
| G21 | `=F21*0.1` | 100 |
| H21 | `=F21+G21` | 1,100 |
| J21 | `=I21*0.1` | 0.90 |
| K21 | `=I21+J21` | 9.90 |
| L21 | `=K21+H21` | 1,109.90 |
| N21 | `=if(M21="Ryse",L21,0)` | 0 |
| O21 | `=if(M21="Ryse",H21*0.03,0)` | 0 |
| P21 | `=IF(M21="Ryse",K21*0.03,0)` | 0 |
| Q21 | `=F21*0.04` | 40 |
| R21 | `=if(M21="Ryse",if(E21 = "Voucher",N21-O21-Q21,0),0)` | 0 |
| S22 | `=SUM(S3:S21)` | 1,057.61145455 |

### Sale & Tax Calculation (60 formulas)

| Cell | Formula | Result |
|---|---|---|
| B4 | `=B3*10%` | 9 |
| G4 | `=G3*10%` | 9.90 |
| G5 | `=G3-G4` | 89.10 |
| B7 | `=B6*0.1` | 0.90 |
| G7 | `=G6*0.1` | 0.90 |
| G8 | `=G6-G7` | 8.10 |
| B9 | `=B6+B3+B4+B7` | 108.90 |
| G9 | `=G3+G6` | 108 |
| B11 | `=3%*B9` | 3.267 |
| G11 | `=3%*G9` | 3.24 |
| B12 | `=4%*B3` | 3.60 |
| G12 | `=4%*G5` | 3.564 |
| B13 | `=SUM(B11:B12)` | 6.867 |
| G13 | `=G11+G12` | 6.804 |
| B14 | `=B3-B12-B11+B6` | 92.133 |
| G14 | `=G5+G8` | 97.20 |
| B15 | `=B4+B7` | 9.90 |
| G15 | `=G4+G7` | 10.80 |
| B17 | `=B14+B15` | 102.033 |
| G17 | `=G9-G13` | 101.196 |
| B20 | `=B9-(B11+B6+B7)` | 95.733 |
| G20 | `=G9-(G11+G6+G7)` | 94.86 |
| B21 | `=B9-(B11)` | 105.633 |
| G21 | `=G9-(G11)` | 104.76 |
| B22 | `=B9` | 108.90 |
| G22 | `=G9` | 108 |
| G26 | `=G25*10%` | 15 |
| B27 | `=B25+B26` | 99 |
| G27 | `=G25-G26` | 135 |
| B29 | `=B28*0.1` | 0.90 |
| G29 | `=G28*0.1` | 0.90 |
| B30 | `=B27+B28+B29` | 108.90 |
| G30 | `=G28+G25+G29` | 159.90 |
| B32 | `=3%*B30` | 3.267 |
| G32 | `=3%*G25` | 4.50 |
| B33 | `=(B28+B29)*3%` | 0.297 |
| G33 | `=(G28+G29)*3%` | 0.297 |
| B34 | `=4%*B25` | 3.60 |
| G34 | `=4%*G27` | 5.40 |
| B35 | `=SUM(B32:B34)` | 7.164 |
| G35 | `=SUM(G32:G34)` | 10.197 |
| B36 | `=B28+B29` | 9.90 |
| G36 | `=G28+G29` | 9.90 |
| B37 | `=B30-(B35+B36)` | 91.836 |
| G37 | `=G30-(G35+G36)` | 139.803 |
| B38 | `=B25+B26` | 99 |
| G38 | `=G25` | 150 |
| B39 | `=B37` | 91.836 |
| G39 | `=G37` | 139.803 |
| B42 | `=B30-(B32+B33+B36)` | 95.436 |
| G42 | `=G30-(G32+G33+G36)` | 145.203 |
| B43 | `=B30-(B32+B33)` | 105.336 |
| G43 | `=G30-(G32+G33)` | 155.103 |
| B44 | `=B30` | 108.90 |
| G44 | `=G30` | 159.90 |
| D54 | `=C54*0.1` | 10 |
| E54 | `=C54+D54` | 110 |
| E55 | `=C55+D55` | 100 |
| E58 | `=C58*D58+C58` | 99 |
| E61 | `=C61*D61+C61` | 99 |
