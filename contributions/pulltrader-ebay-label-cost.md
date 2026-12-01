# Show eBay proceeds after a shipping label in Pulltrader

For a U.S. sports card sold for $8 with $4 shipping paid by the buyer, the estimated eBay selling fee is $1.99. The seller gets $10.01 before postage and $5.01 after a $5 label. The sample includes no buyer tax, promotion or acquisition cost. [eBay’s U.S. fee table](https://www.ebay.com/help/selling/fees-credits-invoices/fee-tables?id=4822) · [Run the example](https://sellersfees.com/compare-selling-fees/?type=cards&price=8&ship=4&label=5)

The patch adds an optional label cost for the whole eBay order. Its separate proceeds figure feeds the comparison, the text summary and the estimate of profit when an acquisition cost is supplied.

The package targets the [tested Pulltrader source](https://github.com/Pulltrader/pulltrader-mcp/commit/722bd355df67d9c2f3af5f05ffdb20cc42d7e0dd). It includes the input description, calculation and examples, plus tests for omission, multiple cards, zero, and a cost that exceeds the payout. All 172 tests and TypeScript checks passed using Node.js 20. The patch was reapplied to a clean copy of the tested revision.

- [Download the patch](pulltrader-ebay-label-cost.patch)
- [Open Pulltrader issue](https://github.com/Pulltrader/pulltrader-mcp/issues/2)

The patch retains Pulltrader’s MIT license notice.
