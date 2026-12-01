# Amazon Individual or Shopify Basic? Compare fees on the same number of orders

This exercise uses a U.S. merchant selling one product in Amazon's Home and Kitchen category. Each order contains one item and has the same total before sales tax across both stores, including any shipping charge. The merchant handles fulfillment. Use the actual checkout total and compare the number of orders you expect to receive on each store.

## Compute the two fees

- Amazon Individual adds $0.99 per item to the Home and Kitchen referral fee of 15% of the total sales price, with a $0.30 minimum. The examples are above that minimum. [Amazon's U.S. selling plans and referral fees](https://sell.amazon.com/pricing)
- Shopify Basic costs $39 per month on monthly billing. The example uses Shopify Payments and a standard U.S. online card at 2.9% + $0.30 per order. [Shopify's U.S. plans and card rates](https://www.shopify.com/pricing)

At a $30 checkout, Amazon Individual costs $5.49 per order and Shopify Basic costs $1.17 per order plus the monthly plan. The per-order difference is $4.32. The tenth order is the first point at which this difference covers the $39 subscription at the same order count.

| Checkout total | Orders | Amazon Individual fees for the month | Shopify Basic fees for the month |
| ---: | ---: | ---: | ---: |
| $20.00 | 12 | $47.88 | $49.56 |
| $20.00 | 13 | $51.87 | $50.44 |
| $30.00 | 9 | $49.41 | $49.53 |
| $30.00 | 10 | $54.90 | $50.70 |
| $50.00 | 5 | $42.45 | $47.75 |
| $50.00 | 6 | $50.94 | $49.50 |

Try one of your products. First calculate the two per-order fees. Then divide Shopify's monthly fee by their difference and round up to a whole order. Compare the totals at that order count and the count immediately below it. If the totals tie, add one more order. This calculation applies when the Shopify card fee is lower than the Amazon per-order fee. Finally, enter a different number of expected orders for each store and see whether the initial result holds.

The exercise compares the stated platform fees. Product costs, postage, advertising, returns, Amazon fulfillment services, higher card rates and optional services are outside the example. The inputs and answers are available in the [six-row CSV](us-amazon-shopify-selling-fees-exercise.csv). Rates checked December 1, 2026. [Read about Amazon plan fees](https://sellersfees.com/amazon-fee-calculator/plans-and-subscriptions/) · [Read about Shopify fees](https://sellersfees.com/shopify-fee-calculator/)
