"""List lots with an unrealized loss that may be worth reviewing for tax-loss harvesting."""
import argparse
import csv
from datetime import date, timedelta
from decimal import Decimal

WINDOW = timedelta(days=30)


def load(path):
    with open(path, newline="", encoding="utf-8-sig") as f:
        return [{"account": r["account"].strip(),
                 "symbol": r["symbol"].strip().upper(),
                 "quantity": Decimal(r["quantity"]),
                 "cost": Decimal(r["cost_per_share"]),
                 "price": Decimal(r["current_price"]),
                 "bought": date.fromisoformat(r["purchase_date"].strip())}
                for r in csv.DictReader(f)]


def find_losses(lots, today, min_loss=Decimal("100")):
    found = []
    for i, lot in enumerate(lots):
        loss = (lot["cost"] - lot["price"]) * lot["quantity"]
        if loss <= 0 or loss < min_loss:
            continue
        # A different lot of the same symbol bought recently, in any account,
        # can trigger the wash-sale rule.
        recent = any(j != i and other["symbol"] == lot["symbol"]
                     and timedelta(0) <= today - other["bought"] <= WINDOW
                     for j, other in enumerate(lots))
        found.append({"account": lot["account"], "symbol": lot["symbol"],
                      "loss": loss, "wash_sale_risk": recent})
    return sorted(found, key=lambda x: x["loss"], reverse=True)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("lots_csv")
    parser.add_argument("--as-of", type=date.fromisoformat, default=date.today())
    parser.add_argument("--min-loss", type=Decimal, default=Decimal("100"))
    args = parser.parse_args()
    results = find_losses(load(args.lots_csv), args.as_of, args.min_loss)
    if not results:
        print("No lots meet the threshold.")
    for r in results:
        flag = "CHECK WASH SALE" if r["wash_sale_risk"] else ""
        print(f"{r['account']}  {r['symbol']:6} loss=${r['loss']:,.2f}  {flag}")


if __name__ == "__main__":
    main()
