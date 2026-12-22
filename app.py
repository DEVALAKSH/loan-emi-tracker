import csv
import reports
from loans import LoanFactory

RESET = "\033[0m"
BOLD = "\033[1m"
CYAN = "\033[96m"
GREEN = "\033[92m"
RED = "\033[91m"
YELLOW = "\033[93m"

STATUS_COLORS = {
    "Paid": GREEN,
    "Overdue": RED,
    "Pending": YELLOW,
}

def color_status(status):
    color = STATUS_COLORS.get(status, "")
    return f"{color}{status:<8}{RESET}"

def get_field(row, key):
    if isinstance(row, dict):
        return row[key]
    return getattr(row, key)

def print_schedule(title, schedule, limit=6):
    print(f"\n{BOLD}{CYAN}=== {title} ==={RESET}")
    header = (
        f"{BOLD}{'Month':>5} | {'Opening':>10} | {'EMI':>10} | "
        f"{'Principal':>10} | {'Interest':>10} | {'Closing':>10} | {'Status':<8}{RESET}"
    )
    print(header)
    print("-" * 81)

    for row in schedule[:limit]:
        month = get_field(row, "month")
        opening = float(get_field(row, "opening"))
        emi = float(get_field(row, "emi"))
        principal = float(get_field(row, "principal"))
        interest = float(get_field(row, "interest"))
        closing = float(get_field(row, "closing"))
        status = get_field(row, "status")

        print(
            f"{month:>5} | "
            f"{opening:>10.2f} | "
            f"{emi:>10.2f} | "
            f"{principal:>10.2f} | "
            f"{interest:>10.2f} | "
            f"{closing:>10.2f} | "
            f"{color_status(status)}"
        )

def print_summary(summary):
    print(f"\n{BOLD}Summary:{RESET}")
    for key, value in summary.items():
        label = key.replace("_", " ").title()
        print(f"  {CYAN}{label:<18}{RESET}: {value}")

def export_schedule(schedule, csv_path):
    for name in ("export_schedule_to_csv", "export_to_csv", "save_schedule_csv", "write_schedule_csv"):
        fn = getattr(reports, name, None)
        if callable(fn):
            fn(schedule, csv_path)
            return

    with open(csv_path, "w", newline="", encoding="utf-8") as handle:
        writer = csv.writer(handle)
        writer.writerow(["month", "opening", "emi", "principal", "interest", "closing", "status"])
        for row in schedule:
            writer.writerow([
                get_field(row, "month"),
                get_field(row, "opening"),
                get_field(row, "emi"),
                get_field(row, "principal"),
                get_field(row, "interest"),
                get_field(row, "closing"),
                get_field(row, "status"),
            ])

home_loan = LoanFactory.create_loan(
    loan_type="home",
    principal=500000,
    annual_rate=8.5,
    tenure_months=60,
    paid_months=2,
    overdue_months=1,
)
home_schedule = home_loan.generate_schedule()
print_schedule("Home Loan (Reducing Balance)", home_schedule, limit=6)
print_summary(home_loan.summary())

personal_loan = LoanFactory.create_loan(
    loan_type="personal",
    principal=100000,
    annual_rate=12.0,
    tenure_months=12,
    paid_months=0,
    overdue_months=0,
)
print(f"\n{BOLD}{CYAN}=== Personal Loan (Flat Rate) ==={RESET}")
print_summary(personal_loan.summary())

csv_path = "home_loan_schedule.csv"
export_schedule(home_schedule, csv_path)
print(f"\n{GREEN}Exported schedule to {csv_path}{RESET}")