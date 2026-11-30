"""Read the published SellersFees scenarios and print a Markdown comparison."""

import argparse
import csv
from decimal import Decimal
from pathlib import Path


def load_rows():
    path = Path(__file__).with_name("seller-fees-study.csv")
    with path.open(encoding="utf-8-sig", newline="") as source:
        return list(csv.DictReader(source))


def money(value):
    return f"${Decimal(value):,.2f}" if value else "Not supplied"


def cell(value):
    return (value or "—").replace("|", r"\|").replace("\n", " ")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("item", nargs="?", help="Exact item name from the study (case-insensitive)")
    parser.add_argument("--price", choices=(25, 100, 200), type=int, default=25)
    parser.add_argument("--marketplace", action="append", default=[], help="Include this marketplace; repeat to compare several")
    parser.add_argument("--list-items", action="store_true", help="Print the item names available in the CSV")
    args = parser.parse_args()

    try:
        rows = load_rows()
    except OSError as exc:
        parser.error(f"Place seller-fees-study.csv next to this script ({exc.strerror}).")

    if args.list_items:
        print("\n".join(sorted({row["Item"] for row in rows})))
        return
    if not args.item:
        parser.error("Give an item name or use --list-items.")

    requested = {name.strip().casefold() for name in args.marketplace}
    matches = [row for row in rows if row["Item"].casefold() == args.item.strip().casefold()]
    if not matches:
        parser.error("Item not found. See --list-items for the names used in the study.")
    available = {row["Marketplace"].casefold() for row in matches}
    if requested - available:
        parser.error("One or more marketplaces are absent for this item. Omit --marketplace to see all available rows.")
    if requested:
        matches = [row for row in matches if row["Marketplace"].casefold() in requested]

    suffix = f" at ${args.price}"
    print(f"{matches[0]['Item']} at ${args.price} (USD). Fees and remainder reflect the conditions in each row.")
    print()
    print("| Marketplace | Category or plan | Fees counted | Share of sale | Remainder | Cash-out fee included | Monthly plan excluded | Other fees not counted | Notes | Sources | Checked |")
    print("| --- | --- | ---: | ---: | ---: | --- | ---: | --- | --- | --- | --- |")
    for row in matches:
        cells = [
            row["Marketplace"], row["Category used"], money(row["Fees" + suffix]),
            row["Fees %" + suffix] + "%", money(row["You keep" + suffix]),
            row["Cash out fee included"], money(row["Monthly plan not included"]) if row["Monthly plan not included"] else "",
            row["Fees not counted"], row["Notes"], row["Page with sources"], row["Checked"],
        ]
        print("| " + " | ".join(cell(value) for value in cells) + " |")


if __name__ == "__main__":
    main()
