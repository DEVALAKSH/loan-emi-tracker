from loans import LoanFactory
from reports import export_csv, get_summary
from tracker import generate_schedule, update_status


def print_schedule_preview(schedule, limit=6):
    print("Month | Opening    | EMI       | Principal | Interest  | Closing    | Status")
    print("-" * 78)
    for row in schedule[:limit]:
        print(
            f"{row['month']:5d} | "
            f"{row['opening']:10.2f} | "
            f"{row['emi']:9.2f} | "
            f"{row['principal']:9.2f} | "
            f"{row['interest']:9.2f} | "
            f"{row['closing']:10.2f} | "
            f"{row['status']}"
        )


def run_demo():
    home_loan = LoanFactory.create_loan("home", 500000, 8.5, 60, mode="reducing")
    personal_loan = LoanFactory.create_loan("personal", 100000, 12.0, 12, mode="flat")

    home_schedule = generate_schedule(home_loan)
    update_status(home_schedule, 1, "Paid")
    update_status(home_schedule, 2, "Paid")
    update_status(home_schedule, 3, "Overdue")

    print("=== Home Loan (Reducing Balance) ===")
    print_schedule_preview(home_schedule, limit=6)
    print("Summary:", get_summary(home_loan, home_schedule))

    personal_schedule = generate_schedule(personal_loan)
    print("\n=== Personal Loan (Flat Rate) ===")
    print("Summary:", get_summary(personal_loan, personal_schedule))

    output_path = export_csv(home_schedule, "home_loan_schedule.csv")
    print(f"\nExported schedule to {output_path}")


if __name__ == "__main__":
    run_demo()