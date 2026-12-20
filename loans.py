from strategies import FlatRateStrategy, InterestCalculationStrategy, ReducingBalanceStrategy


class Loan:
    def __init__(
        self,
        loan_type: str,
        principal: float,
        annual_rate: float,
        months: int,
        strategy: InterestCalculationStrategy,
    ):
        if principal <= 0:
            raise ValueError("Principal must be greater than 0.")
        if months <= 0:
            raise ValueError("Tenure (months) must be greater than 0.")
        if annual_rate < 0:
            raise ValueError("Annual interest rate cannot be negative.")

        self.loan_type = loan_type
        self.principal = float(principal)
        self.annual_rate = float(annual_rate)
        self.months = int(months)
        self.strategy = strategy

    def get_emi(self) -> float:
        return self.strategy.calculate_emi(self.principal, self.annual_rate, self.months)


class LoanFactory:
    LOAN_TYPES = {
        "home": "Home Loan",
        "personal": "Personal Loan",
        "car": "Car Loan",
        "education": "Education Loan",
    }

    STRATEGIES = {
        "reducing": ReducingBalanceStrategy,
        "flat": FlatRateStrategy,
    }

    @classmethod
    def create_loan(
        cls,
        loan_type: str,
        principal: float,
        annual_rate: float,
        months: int,
        mode: str = "reducing",
    ) -> Loan:
        type_key = loan_type.strip().lower()
        if type_key not in cls.LOAN_TYPES:
            raise ValueError(f"Unsupported loan type: {loan_type}")

        mode_key = mode.strip().lower()
        if mode_key not in cls.STRATEGIES:
            raise ValueError(f"Unsupported calculation mode: {mode}")

        strategy = cls.STRATEGIES[mode_key]()
        return Loan(cls.LOAN_TYPES[type_key], principal, annual_rate, months, strategy)