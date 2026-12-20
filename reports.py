import csv


def get_summary(loan, schedule):
    total_scheduled = round(sum(row["emi"] for row in schedule), 2)
    total_interest = round(sum(row["interest"] for row in schedule), 2)
    total_paid = round(sum(row["emi"] for row in schedule if row["status"] == "Paid"), 2)
    overdue_amount = round(sum(row["emi"] for row in schedule if row["status"] == "Overdue"), 2)
    remaining_balance = round(total_scheduled - total_paid, 2)

    return {
        "loan_type": loan.loan_type,
        "monthly_emi": loan.get_emi(),
        "total_interest": total_interest,
        "total_payable": total_scheduled,
        "total_paid": total_paid,
        "overdue_amount": overdue_amount,
        "remaining_balance": remaining_balance,
    }


def export_csv(schedule, filename="emi_schedule.csv"):
    fieldnames = ["month", "opening", "emi", "principal", "interest", "closing", "status"]
    with open(filename, "w", newline="", encoding="utf-8") as handle:
        writer = csv.DictWriter(handle, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(schedule)
    return filename