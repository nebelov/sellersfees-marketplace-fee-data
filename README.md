# U.S. marketplace selling fees dataset

This snapshot, with rates checked through December 7, 2026, covers published selling fees for 37 item types across 33 U.S. online marketplaces. It models what each seller pays and keeps on a $25, $100 or $200 sale. The source table has 308 marketplace and item scenarios. Amazon plans and Poshmark Home appear as separate display names where a plan or category changes the comparison. [Original SellersFees study and methodology](https://sellersfees.com/seller-fees-study/)

## Download and run

| File | Use |
| --- | --- |
| [seller-fees-study.csv](seller-fees-study.csv) | Copy of the [study CSV](https://sellersfees.com/data/csv/seller-fees-study.csv), one row per item, marketplace and category or plan |
| [seller-fees-study-long.csv](seller-fees-study-long.csv) | Same values in 924 rows, one per modeled price |
| [compare_fees.py](compare_fees.py) | Print a readable comparison for an item at one of the three prices |
| [reshape_fees.py](reshape_fees.py) | Rebuild the long CSV from the original |
| [eBay shipping and profit worksheet](examples/ebay-shipping-profit-worksheet.xlsx) | Editable Excel exercise for comparing shipping charges, eBay fees and profit on a U.S. sale |
| [eBay proceeds after a shipping label](contributions/pulltrader-ebay-label-cost.md) | A worked order and tested contribution for Pulltrader’s comparison tool. |
| [U.S. marketplace fee thresholds](examples/us-marketplace-fee-thresholds.md) | Seventeen worked examples for pricing apparel, sneakers and trading cards around fee thresholds |
| [Etsy and eBay pricing exercises](examples/us-marketplace-pricing-exercises.csv) | Eight classroom scenarios for shipping charges, label costs and the order volume needed after a discount |
| [January 2027 Amazon fulfillment fees](examples/us-amazon-fba-january-2027.csv) | Four U.S. products compared across three rate periods, with the change for 100 units |
| [Etsy vs Shopify Basic at 18 and 19 monthly orders](examples/us-etsy-shopify-monthly-break-even.md) | A practice calculation comparing listing fees, card fees and the monthly Basic subscription |
| [Keeping your order volume when moving from Etsy to Shopify](examples/us-etsy-shopify-order-volume-exercise.md) | Four examples show when lower per-order fees cover a monthly plan after materials and shipping, even if the new store sells fewer orders. |
| [CollX bank withdrawal scenarios](examples/us-collx-bank-withdrawal-examples.csv) | Five examples of the $10 minimum and $2 transfer fee, with the [CollX selling fee calculator](https://sellersfees.com/collx-fee-calculator/) for the balance before withdrawal |
| [eBay partial-refund scenarios](examples/us-ebay-partial-refunds.csv) | Seven cases separating the original eBay fee, fee credit and retained fee, with the official seller rules |
| [U.S. eBay refund ledger exercise](examples/us-ebay-refund-ledger-exercise.csv) | Two synthetic versions of a $100 U.S. No Store sale in a category charged 13.6% plus $0.40, with a $25 refund and no other costs. Add the eBay balance and outside cash changes for each case. The order effect is $64.40 with a $3.40 fee credit on eBay or $61.00 with the refund outside eBay. See the [eBay fee credit rules](https://www.ebay.com/help/selling/fees-credits-invoices/fee-credits?id=4128) and the [eBay selling fee calculator](https://sellersfees.com/ebay-fee-calculator/). |
| [GreatCollections auction settlement exercise](examples/us-greatcollections-auction-settlement.md) | Four examples separate the hammer price, seller’s fee and first listing fee; the buyer’s fee is shown separately. |
| [HiBid auction bid-fee budget](examples/us-hibid-unique-bid-fee-budget.md) | An editable Excel example applies HiBid’s $150 cap to each auction and shows how different mixes affect the annual fee. |
| [The RealReal handbag cash-offer worksheet](examples/us-the-realreal-handbag-cash-offer.md) | Editable Excel model for the sale price needed to reach an upfront offer under the published U.S. Handbags rates. |
| [Designer handbag buyout thresholds](examples/us-designer-handbag-buyout-thresholds.md) | Seven cash-offer targets for FASHIONPHILE consignment and new U.S. Vestiaire Collective listings, with a markdown example. |
| [Phone trade-in vs. marketplace sale](examples/us-phone-trade-in-vs-marketplace.md) | Nine US examples show the eBay or Mercari sale price that matches a kiosk offer after fees and postage. |
| [Amazon Individual vs Shopify Basic selling fee exercise](examples/us-amazon-shopify-selling-fees-exercise.md) | Six U.S. cases compare monthly platform fees at $20, $30 and $50 checkouts. |
| [Whatnot U.S. tier and checkout fees](examples/us-whatnot-tier-and-checkout-fees.md) | Sixteen $100-item examples show how the category, sales tier and checkout amount affect fees. |
| [Helcim and Stripe checkout, keyed cards and invoices](examples/us-helcim-stripe-online-keyed-invoice.md) | Fifteen examples show the Helcim interchange and network cost that matches Stripe for each U.S. payment route. |
| [Payoneer annual fee in a rolling 12-month period](examples/us-payoneer-annual-fees.md) | Eight examples and 33 dated receipts show the $6,000 threshold, the first-year paid-plan exception, and the separate first-card fee. |
| [Discogs shipping charges and Media Mail postage](examples/us-discogs-media-mail-postage.md) | Nine U.S. examples show how the 9% marketplace fee changes the shipping amount available for postage. |
| [Private RV listings and consignment](examples/us-rv-private-sale-consignment.md) | Six U.S. cases use published listing and consignment fees to show the private-sale price that matches a consignment payout. |
| [U.S. import quotes per saleable unit](examples/us-import-quote-saleable-unit-cost.md) | Two air quotes with six quantity scenarios show the difference between the import subtotal and the cost at the warehouse. |
| [Clothing sale fees at $25 and $200](examples/us-clothing-seller-fees-chart.md) | A chart and 16 source rows compare the fee share across eight U.S. marketplaces. |
| [UPS Ground Daily Rates from December 21, 2026](examples/us-ups-ground-daily-december-21-2026.md) | Twenty-four U.S. package examples compare transportation and the residential surcharge before and after the change. |
| [USPS Heavy Printed Matter weight rounding](examples/us-usps-hpm-weight-rounding.md) | Twelve commercial nonpresorted examples apply the half-pound and full-pound postage steps for qualifying parcels. |
| [USPS Ground Advantage postage across the holidays and January 17](examples/usps-ground-advantage-january-2027.md) | Forty published commercial parcel comparisons using the July, holiday and proposed January price files. |
| [January 2027 Media Mail vs. Ground Advantage retail postage](examples/usps-media-vs-ground-retail-january-2027.md) | 560 comparisons of the October final and January proposed price files by pound and zone. |
| [U.S. seller fee and shipping calendar](examples/us-seller-fee-calendar.md) | Twelve dates with official sources and an iCalendar file that sellers can add to their calendars. |
| [Faire payout timing examples](examples/us-faire-payout-examples.csv) | Nine $100 examples of marketplace and eligible Faire Direct payouts. Use the [Faire fee calculator](https://sellersfees.com/faire-fee-calculator/) for a different order amount. |

Download the files together. Both scripts use Python 3 and its standard library.

```sh
python3 compare_fees.py "Guitars and basses" --price 25 --marketplace "eBay" --marketplace "Sweetwater Gear Exchange"
python3 compare_fees.py "Guitars and basses" --price 200 --marketplace "eBay" --marketplace "Sweetwater Gear Exchange"
python3 reshape_fees.py
```

The $25 scenario counts $2.08 in eBay fees and $1.88 in Sweetwater Gear Exchange fees for a cash payout. At $200, the same comparison yields $13.80 and $15.00. Both examples use the published category and account details in the table. [Compare using your own price and shipping](https://sellersfees.com/compare-selling-fees/?type=guitars)

## Amazon fulfillment fees in January 2027

The [four U.S. rate examples](examples/us-amazon-fba-january-2027.csv) compare the 2026 non-peak period from January 15 through October 14, the holiday period from October 15, 2026 through January 14, 2027, and the 2027 non-peak period from January 15 through October 14. Every change equals the difference between two base fees multiplied by 100 units. The figures exclude the fuel and logistics surcharge, referral fees, storage and other costs. Each row links to the applicable Amazon schedule. [SellersFees guide to Amazon fulfillment fees](https://sellersfees.com/amazon-fba-fees/)

## Read the amounts with their conditions

The study models U.S. transactions without sales tax, buyer-paid shipping or optional promotions. Monthly subscription prices are recorded outside the fees counted per sale. Etsy’s Offsite Ads label identifies the shop option. The modeled totals leave optional ads off. Some rows exclude an additional fee or include a cash-out fee; see the conditions before ranking results. The figures describe the three scenarios, and the CSV records when the underlying rates were checked.

| Original field | Meaning |
| --- | --- |
| Item, Marketplace, Category used | What was sold, the platform and the applied category or account plan |
| Fees at $25/$100/$200 | Fees counted at the indicated price, in U.S. dollars |
| Fees % at $25/$100/$200 | Counted fees as a percentage of the sale price |
| You keep at $25/$100/$200 | Sale price less the counted fees, in U.S. dollars |
| Monthly plan not included | Monthly plan price outside the modeled sale fees, when applicable |
| Cash out fee included | Whether the modeled fees include a cash-out deduction |
| Fees not counted, Notes | Other fee limitations and scenario details |
| Page with sources, Checked | SellersFees page linking to the marketplace's official rates and the date checked |

Rates were checked from November 12 through December 7, 2026. The two CSV files are available under [CC BY 4.0](https://creativecommons.org/licenses/by/4.0/). Credit SellersFees, link to the [original study](https://sellersfees.com/seller-fees-study/#data) and identify any changes when reusing the data.
