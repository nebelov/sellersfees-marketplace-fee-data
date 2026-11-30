"""Put one modeled sale price on each row without changing the original CSV."""

import csv
import os
import tempfile
from pathlib import Path


PRICES = (25, 100, 200)
METADATA = {
    "Item": "item",
    "Marketplace": "marketplace",
    "Category used": "category_or_plan",
    "Monthly plan not included": "monthly_plan_excluded_usd",
    "Cash out fee included": "cash_out_fee_included",
    "Fees not counted": "other_fees_not_counted",
    "Notes": "notes",
    "Page with sources": "source_url",
    "Checked": "rates_checked",
}
PRICE_FIELDS = {
    "Fees": "fees_counted_usd",
    "Fees %": "fee_percent_of_price",
    "You keep": "remainder_after_counted_fees_usd",
}
KEY = ("item", "marketplace", "category_or_plan", "price_usd")


def main():
    source = Path(__file__).with_name("seller-fees-study.csv")
    destination = source.with_name("seller-fees-study-long.csv")
    with source.open(newline="", encoding="utf-8-sig") as stream:
        original = csv.DictReader(stream)
        expected = set(METADATA) | {f"{field} at ${price}" for price in PRICES for field in PRICE_FIELDS}
        if set(original.fieldnames or ()) != expected:
            raise ValueError("The source CSV has changed columns. Review the column mapping first.")
        pairs = list(original)

    rows = []
    for pair in pairs:
        for price in PRICES:
            keys = {target: pair[field] for field, target in METADATA.items()}
            amounts = {target: pair[f"{field} at ${price}"] for field, target in PRICE_FIELDS.items()}
            rows.append({**keys, "price_usd": str(price), **amounts})

    with tempfile.TemporaryDirectory(dir=destination.parent, prefix=".fees-long-") as folder:
        stage = Path(folder) / destination.name
        with stage.open("w", encoding="utf-8", newline="") as staged:
            writer = csv.DictWriter(staged, fieldnames=[*METADATA.values(), "price_usd", *PRICE_FIELDS.values()], lineterminator="\n")
            writer.writeheader()
            writer.writerows(rows)
            staged.flush()
            os.fsync(staged.fileno())
        with stage.open(encoding="utf-8", newline="") as written:
            verified = list(csv.DictReader(written))
        if verified != rows or len({tuple(row[field] for field in KEY) for row in verified}) != len(rows):
            raise ValueError("The output changed a source value or contains duplicate scenario keys.")
        stage.replace(destination)

    print(f"Created {destination.name} with {len(rows)} price scenarios.")


if __name__ == "__main__":
    main()
