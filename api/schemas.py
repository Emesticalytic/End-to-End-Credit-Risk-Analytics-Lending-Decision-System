from pydantic import BaseModel


class LoanApplication(BaseModel):
    age: int
    income: float
    employment_years: int
    employment_type: str
    education_level: str
    credit_score: int
    credit_utilisation: float
    existing_loans: int
    previous_defaults: int
    loan_amount: float
    loan_term_months: int
    interest_rate: float
    loan_purpose: str
    debt: float
    late_payments: int
    debt_to_income: float
    loan_to_income: float