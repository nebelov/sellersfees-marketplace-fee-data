# Estimating HiBid’s unique-bid fee for a year of auctions

HiBid charges an auctioneer $0.25 for each distinct bidder on each lot, up to $150 per auction. If one bidder raises their bid several times on the same lot, the auctioneer counts that bidder once for that lot. If the same bidder bids on two lots, count two pairs. The $150 cap is applied independently to each auction. [AuctionFlex fee rule](https://help.auctionflex.com/en/articles/11887640-unique-bid-fees)

| Example auction group | Auctions in the year | Distinct bidder–lot pairs per auction | Bid fee per auction | Annual bid fee |
| --- | ---: | ---: | ---: | ---: |
| Smaller auctions | 12 | 100 | $25 | $300 |
| Busier auctions | 12 | 700 | $150 | $1,800 |
| Total for these groups | 24 | | | $2,100 |

If every auction reached the cap, the same 24 events would cost $3,600 for this fee. At the illustrative mix above, the annual total is $1,500 lower. Averaging the activity first gives 400 pairs per event and a $2,400 estimate. Apply the cap to each auction or group of identical auctions, then add the resulting fees.

[Download the Excel worksheet](us-hibid-unique-bid-fee-budget.xlsx) and replace the yellow inputs with your counts. It keeps the unique-bid fee separate from the platform’s percentage fee, webcast setup, payment processing, subscriptions and any commission charged by the auction house to a consignor. Rates checked December 1, 2026. [AuctionFlex pricing](https://www.auctionflex.com/hibid-pricing.htm) · [HiBid consignment help](https://help.hibid.com/en/articles/18353696-consign-items-through-an-auctioneer-on-hibid) · [SellersFees HiBid fee reference](https://sellersfees.com/hibid-fees/)
