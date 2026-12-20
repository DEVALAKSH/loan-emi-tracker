import csv
import unittest

from loans import LoanFactory
from reports import export_csv, get_summary
from tracker import generate_schedule, update_status


class TestLoanEmiTracker(unittest.TestCase):
    def test_reducing_balance_amortization(self):
        loan = LoanFactory.create_loan("home", 500000, 8.5, 60, mode="reducing")
        schedule = generate_schedule(loan)
        self.assertEqual(len(schedule), 60)
        self.assertEqual(schedule[-1]["closing"], 0.0)
        self.assertGreater(schedule[0]["interest"], schedule[11]["interest"])

    def test_flat_rate_higher_total_interest(self):
        reducing_loan = LoanFactory.create_loan("personal", 100000, 12.0, 12, mode="reducing")
        flat_loan = LoanFactory.create_loan("personal", 100000, 12.0, 12, mode="flat")

        red_summary = get_summary(reducing_loan, generate_schedule(reducing_loan))
        flat_summary = get_summary(flat_loan, generate_schedule(flat_loan))
        self.assertGreater(flat_summary["total_interest"], red_summary["total_interest"])

    def test_zero_interest_edge_case(self):
        loan = LoanFactory.create_loan("car", 120000, 0.0, 12, mode="reducing")
        schedule = generate_schedule(loan)
        self.assertEqual(loan.get_emi(), 10000.0)
        self.assertTrue(all(row["interest"] == 0.0 for row in schedule))

    def test_payment_and_overdue_tracking(self):
        loan = LoanFactory.create_loan("education", 240000, 9.0, 24, mode="reducing")
        schedule = generate_schedule(loan)
        before = get_summary(loan, schedule)

        self.assertTrue(update_status(schedule, 1, "Paid"))
        self.assertTrue(update_status(schedule, 2, "Overdue"))
        after = get_summary(loan, schedule)

        self.assertEqual(after["total_paid"], schedule[0]["emi"])
        self.assertEqual(after["overdue_amount"], schedule[1]["emi"])
        self.assertEqual(after["remaining_balance"], round(before["total_payable"] - schedule[0]["emi"], 2))

    def test_invalid_loan_type_raises(self):
        with self.assertRaises(ValueError):
            LoanFactory.create_loan("crypto", 50000, 10.0, 12)

    def test_csv_export(self):
        loan = LoanFactory.create_loan("car", 120000, 8.0, 6, mode="reducing")
        schedule = generate_schedule(loan)
        path = export_csv(schedule, "test_schedule.csv")
        with open(path, newline="", encoding="utf-8") as handle:
            rows = list(csv.DictReader(handle))
        self.assertEqual(len(rows), 6)


if __name__ == "__main__":
    unittest.main()