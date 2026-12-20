from abc import ABC, abstractmethod


class InterestCalculationStrategy(ABC):
    @abstractmethod
    def calculate_emi(self, principal: float, annual_rate: float, months: int) -> float:
        pass

    @abstractmethod
    def calculate_monthly_interest(self, balance: float, principal: float, annual_rate: float) -> float:
        pass


class ReducingBalanceStrategy(InterestCalculationStrategy):
    def calculate_emi(self, principal: float, annual_rate: float, months: int) -> float:
        rate = annual_rate / (12 * 100)
        if rate == 0:
            return round(principal / months, 2)
        factor = (1 + rate) ** months
        return round(principal * rate * factor / (factor - 1), 2)

    def calculate_monthly_interest(self, balance: float, principal: float, annual_rate: float) -> float:
        rate = annual_rate / (12 * 100)
        return round(balance * rate, 2)


class FlatRateStrategy(InterestCalculationStrategy):
    def calculate_emi(self, principal: float, annual_rate: float, months: int) -> float:
        total_interest = principal * (annual_rate / 100) * (months / 12)
        return round((principal + total_interest) / months, 2)

    def calculate_monthly_interest(self, balance: float, principal: float, annual_rate: float) -> float:
        return round((principal * (annual_rate / 100)) / 12, 2)