# 53 Non-Card Payout Cases — Execution Report

- **Generated:** 2026-12-26 23:30:58
- **Organisation:** `1201` (`https://staging.ryse.today`)
- **Total Cases:** `53` (run in batches of 5)
- **Summary:** **2 PASS** | **4 FAIL** | **47 BLOCKED**

## Results by Batch

| Batch | Case ID | Title | Status | Order Ref / PK | Details / Issues |
|---|---|---|---|---|---|
| 1 | TC-004 | Checkout tax display follows the store setting | **BLOCKED** | - | UI/Storefront check (requires multi-store B inclusive vs Store A exclusive UI comparison). |
| 1 | TC-021 | Voucher paid offline | **PASS** | CH-5LKA-137433 (pk=17993) | All checked payout fields match settlement rules. |
| 1 | TC-022 | Complimentary voucher approved | **FAIL** | CH-5LKA-230891 (pk=17994) | received_by_ryse: expected 0.00, actual NULL; ryse_fee: expected 0.00, actual 4.00; treasury_amount: expected 0.00, actual NULL; voucherpayouts.treasury_closing_balance: expected 0.00, actual NULL |
| 1 | TC-023 | Complimentary order rejected | **BLOCKED** | - | Missing complimentary rejection endpoint payload in docs. |
| 1 | TC-026 | Complimentary order with 2 vouchers | **BLOCKED** | - | Multi-item complimentary payload (2 vouchers in one order) not verified in order_vouchers.py. |
| 2 | TC-027 | Complimentary order cannot include a product | **FAIL** | ['14436', 'CH-5LKA-502597', '9280', 'pending'] | API accepted a physical product in complimentary order instead of rejecting it. |
| 2 | TC-029 | Second redemption empties the balance | **BLOCKED** | - | Missing outlet voucher redemption endpoint payload (/outlet-voucher-redeemed/ undocumented). |
| 2 | TC-031 | Over-redemption refused | **BLOCKED** | - | Missing outlet voucher redemption endpoint payload (/outlet-voucher-redeemed/ undocumented). |
| 2 | TC-032 | Redeem exactly the balance | **BLOCKED** | - | Missing outlet voucher redemption endpoint payload (/outlet-voucher-redeemed/ undocumented). |
| 2 | TC-034 | Offline voucher redemption pays nothing | **BLOCKED** | - | Missing outlet voucher redemption endpoint payload (/outlet-voucher-redeemed/ undocumented). |
| 3 | TC-035 | Complimentary voucher redemption pays nothing | **BLOCKED** | - | Missing outlet voucher redemption endpoint payload (/outlet-voucher-redeemed/ undocumented). |
| 3 | TC-038 | Discount-price voucher redeemed at face value | **BLOCKED** | - | Requires card/promo prerequisite order (VCH-M100 bought with TEST20) + outlet redemption. |
| 3 | TC-042 | Offline voucher expires unused | **BLOCKED** | - | Requires voucher expiry cron job / past end-date manipulation. |
| 3 | TC-043 | Complimentary voucher expires | **BLOCKED** | - | Requires voucher expiry cron job / past end-date manipulation. |
| 3 | TC-044 | Expired voucher cannot be redeemed | **BLOCKED** | - | Requires expired voucher + outlet redemption endpoint. |
| 4 | TC-045 | Voucher active on its last valid day | **BLOCKED** | - | Requires outlet redemption endpoint on last valid day. |
| 4 | TC-050 | Product paid £50 by voucher + £71 offline | **FAIL** | CH-5LKA-704172 (pk=17996) | item_base_price: expected 5000.00, actual 4950.00; item_gross: expected 5450.00, actual 5400.00; ryse_fee: expected 198.17, actual 198.00; property_payout: expected -198.17, actual -198.00; voucherpayouts: no Redeemed row found with redeem_order_id=17996 |
| 4 | TC-051 | Product fully paid by voucher | **BLOCKED** | - | No active monetary voucher with balance >= product gross (6050) available: No active voucher with remaining_balance >= 50 found in voucherpayouts. |
| 4 | TC-055 | Voucher code at storefront checkout | **BLOCKED** | - | Storefront UI checkout check (voucher code entry). |
| 4 | TC-056 | Voucher on admin payment panel | **BLOCKED** | - | Admin UI payment panel check. |
| 5 | TC-058 | Buy a voucher paid in full with another voucher | **FAIL** | - | Exception: 400 Client Error: Bad Request for url: https://staging.ryse.today/sl-api/process/webapi_handler/apply-voucher |
| 5 | TC-059 | Admin offline product order | **PASS** | CH-5LKA-436321 (pk=17997) | All checked payout fields match settlement rules. |
| 5 | TC-062 | Product item status flow | **BLOCKED** | - | Requires product item status progression (shipped/delivered) in admin/Magento. |
| 5 | TC-064 | Offline mixed basket (product + vouchers) | **BLOCKED** | - | Multi-item mixed basket (product + 2 vouchers) offline payload not yet supported in order_vouchers.py. |
| 5 | TC-066 | Not-deducted fee is not charged twice | **BLOCKED** | - | Requires closing a weekly payout cycle and running the payout cycle job. |
| 6 | TC-073 | Refund of an offline order | **BLOCKED** | - | Missing offline order refund endpoint payload. |
| 6 | TC-075 | Refund goes into the refund week | **BLOCKED** | - | Requires card-paid order from week 1 + refund endpoint. |
| 6 | TC-079 | Partly redeemed voucher cannot be refunded | **BLOCKED** | - | Requires card-paid voucher + outlet redemption + refund endpoint. |
| 6 | TC-080 | Expired voucher cannot be refunded | **BLOCKED** | - | Requires expired voucher + refund endpoint. |
| 6 | TC-081 | Cancelled voucher cannot be redeemed | **BLOCKED** | - | Requires refunded/cancelled card voucher + outlet redemption. |
| 7 | TC-085 | Ryse fee moved to the Ryse payout channel | **BLOCKED** | - | Requires Repayd weekly sweep / payout cycle job. |
| 7 | TC-088 | Hotel payout channel to hotel bank | **BLOCKED** | - | Requires Repayd weekly sweep / hotel bank payout cycle job. |
| 7 | TC-091 | Offline Ryse fee recovered from the next payout | **BLOCKED** | - | Requires weekly payout cycle job across 2 weeks. |
| 7 | TC-092 | Offline voucher expiry share recovered from a later payout | **BLOCKED** | - | Requires voucher expiry cron + weekly payout cycle job. |
| 7 | TC-095 | Below-minimum payout stays pending | **BLOCKED** | DB-CHECK | Payout cycle trigger needed; current payoutconfig=[] |
| 8 | TC-096 | End-of-cycle reconciliation | **BLOCKED** | - | Requires completed end-of-cycle Repayd + Ryse reconciliation job. |
| 8 | TC-097 | Payouts tiles equal the sum of rows | **BLOCKED** | DB-CHECK | Admin UI tiles comparison required; latest payoutsummary rows=0 |
| 8 | TC-100 | Order item payouts hidden from property users | **BLOCKED** | - | Requires property-level (hotel admin) login credentials to verify column visibility in UI. |
| 8 | TC-101 | CSV export totals equal the screen | **BLOCKED** | - | Requires Admin UI CSV export download and comparison. |
| 8 | TC-102 | Batch job rerun and week boundary | **BLOCKED** | - | Requires Sunday 23:59 / Monday 00:01 timestamps and batch rerun job. |
| 9 | NEW-09 | Offline voucher, partly redeemed, expires | **BLOCKED** | - | Requires voucher expiry cron job + outlet redemption. |
| 9 | NEW-10 | Expiry job run twice | **BLOCKED** | - | Requires voucher expiry cron job run twice. |
| 9 | NEW-11 | Exact expiry boundary | **BLOCKED** | - | Requires midnight boundary + outlet redemption endpoint. |
| 9 | NEW-12 | Reinstated Ryse share is not netted | **BLOCKED** | - | Requires TC-047 card/reinstatement prerequisite + week 2 payout cycle. |
| 9 | NEW-13 | Two redemptions at the same moment | **BLOCKED** | - | Requires concurrent outlet redemption endpoint. |
| 10 | NEW-15 | Expired, cancelled or empty voucher at checkout | **BLOCKED** | - | Requires storefront/admin checkout validation for expired/cancelled/empty voucher. |
| 10 | NEW-20 | Refund of an order paid fully by voucher | **BLOCKED** | - | Requires refund UI/endpoint on TC-051 order. |
| 10 | NEW-21 | Refund takes pay-in below zero | **BLOCKED** | - | Requires refund + weekly payout cycle job. |
| 10 | NEW-24 | Ryse oldest first, with the stop rule | **BLOCKED** | - | Requires Repayd payout cycle job with £10 balance and multiple pending Ryse payouts. |
| 10 | NEW-25 | Exactly the minimum payout | **BLOCKED** | DB-CHECK | Payout cycle trigger needed; current payoutconfig=[] |
| 11 | NEW-26 | Biweekly and monthly hotels | **BLOCKED** | - | Requires biweekly & monthly hotel payout cycle triggers. |
| 11 | NEW-27 | Repayd transfer fails | **BLOCKED** | - | Requires simulated Repayd transfer failure in payout cycle. |
| 11 | NEW-28 | A hotel cannot see another hotel | **BLOCKED** | - | Requires two separate hotel user logins in Admin UI. |
