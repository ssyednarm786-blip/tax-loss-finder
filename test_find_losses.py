import unittest
from datetime import date

from find_losses import find_losses, load


class FindLossTests(unittest.TestCase):
    def setUp(self):
        self.results = find_losses(load("sample/lots.csv"), date(2026, 12, 12))

    def test_only_large_losses_biggest_first(self):
        self.assertEqual([r["symbol"] for r in self.results], ["VXUS", "VTI"])
        self.assertEqual([r["loss"] for r in self.results], [800, 400])

    def test_wash_sale_flag(self):
        self.assertEqual([r["wash_sale_risk"] for r in self.results], [True, False])


if __name__ == "__main__":
    unittest.main()
