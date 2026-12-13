# Tax-Loss Finder
Scans tax lots and lists unrealized losses for an advisor to review, flagging
possible wash sales from purchases of the same symbol in the past 30 days.

    python3 find_losses.py sample/lots.csv --as-of 2026-12-12
    python3 -m unittest -v

Python 3.8+, no dependencies. Sample data is fictional.

Limitations: a screening aid, not tax advice. It assumes the file lists taxable
and retirement lots but does not tell them apart (a loss inside an IRA is not
deductible). It does not check purchases in the 30 days after a sale, sold lots,
spouse accounts or "substantially identical" funds.
