def generate_schedule(loan):
    emi = loan.get_emi()
    balance = loan.principal
    schedule = []

    for month in range(1, loan.months + 1):
        interest = loan.strategy.calculate_monthly_interest(balance, loan.principal, loan.annual_rate)
        principal_paid = round(emi - interest, 2)

        if principal_paid < 0:
            principal_paid = 0.0
        if month == loan.months or principal_paid > balance:
            principal_paid = round(balance, 2)

        actual_installment = round(principal_paid + interest, 2)
        closing = round(max(balance - principal_paid, 0.0), 2)

        schedule.append(
            {
                "month": month,
                "opening": round(balance, 2),
                "emi": actual_installment,
                "principal": principal_paid,
                "interest": interest,
                "closing": closing,
                "status": "Pending",
            }
        )
        balance = closing

    return schedule


def update_status(schedule, month_number: int, status: str) -> bool:
    valid_statuses = {"Pending", "Paid", "Overdue"}
    if status not in valid_statuses:
        raise ValueError(f"Invalid status: {status}")

    for row in schedule:
        if row["month"] == month_number:
            row["status"] = status
            return True
    return False