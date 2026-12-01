# Helcim vs. Stripe for checkout, keyed cards and invoices

On a $100 U.S. domestic card payment, Stripe's standard checkout costs $3.20. Manually entering the card raises that to $3.70. If the customer pays a one-time Stripe Invoicing Starter invoice online, the total is $3.60, including $0.40 for the invoice.

At Helcim's first volume tier, the margin on that $100 payment is $0.75, plus the actual interchange and network costs. To match Stripe, those costs would need to be $2.45 for checkout, $2.95 for a manually entered card, or $2.85 for the paid invoice. Use the cost for the same type of payment from a merchant statement.

| $100 payment method | Stripe fee | Helcim margin | Helcim interchange and network costs that make the total equal |
| --- | ---: | ---: | ---: |
| Online checkout | $3.20 | $0.75 | $2.45 |
| Manually entered domestic card | $3.70 | $0.75 | $2.95 |
| One-time invoice paid online by card | $3.60 | $0.75 | $2.85 |

[Download 15 examples as CSV](us-helcim-stripe-online-keyed-invoice.csv)

## Check the pricing tier first

The table uses a $25,000 average monthly card volume for Helcim over the prior three months. For a business on Helcim's next tier at $75,000, the markup on a $100 payment falls to $0.65. The cost that matches Stripe checkout rises to $2.55. With 750 identical payments in a month, Stripe checkout is $2,400. Helcim's margin is $487.50, and the amount left for interchange and network costs is $1,912.50. [Helcim volume tiers](https://learn.helcim.com/docs/volume-discounts) · [Helcim fees reference](https://sellersfees.com/helcim-fees/)

For a quick check of an existing pricing table, the $10,000 monthly case made up of 200 payments of $50 costs $350 on Stripe checkout or $400 when the merchant enters all 200 domestic cards manually. At the same invoice size, 200 card-paid one-time Starter invoices cost $390. [Stripe card processing fees](https://stripe.com/pricing) · [Stripe Invoicing Starter](https://stripe.com/invoicing/pricing)

Helcim charges the published card processing margin on online and manually entered payments, and its invoicing software has no separate invoice charge. The card-network costs can vary with the card and the way the payment enters the system. The examples use standard U.S. pricing for one successful payment at a time. They leave out recurring billing, custom rates, international cards, refunds and optional services. Rates checked December 1, 2026. [Helcim U.S. fee disclosures](https://legal.helcim.com/us/fee-disclosures/) · [Helcim invoicing](https://www.helcim.com/online-invoicing/)
