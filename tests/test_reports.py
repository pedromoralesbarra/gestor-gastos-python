import unittest

from expense_tracker.models import Movement
from expense_tracker.reports import calculate_summary, expenses_by_category, filter_by_month


class ReportsTest(unittest.TestCase):
    def setUp(self) -> None:
        self.movements = [
            Movement("1", "ingreso", "2026-05-01", "Sueldo", "trabajo", 800000),
            Movement("2", "gasto", "2026-05-02", "Supermercado", "comida", 45000),
            Movement("3", "gasto", "2026-05-03", "Metro", "transporte", 1200),
            Movement("4", "gasto", "2026-04-20", "Pan", "comida", 2000),
        ]

    def test_calculate_summary(self) -> None:
        summary = calculate_summary(self.movements)

        self.assertEqual(summary["income"], 800000)
        self.assertEqual(summary["expenses"], 48200)
        self.assertEqual(summary["balance"], 751800)

    def test_expenses_by_category(self) -> None:
        totals = expenses_by_category(self.movements)

        self.assertEqual(totals["comida"], 47000)
        self.assertEqual(totals["transporte"], 1200)

    def test_filter_by_month(self) -> None:
        filtered = filter_by_month(self.movements, "2026-05")

        self.assertEqual(len(filtered), 3)
        self.assertTrue(all(item.date.startswith("2026-05") for item in filtered))


if __name__ == "__main__":
    unittest.main()
