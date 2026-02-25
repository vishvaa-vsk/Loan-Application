class LoanApplication:
    def __init__(self, applicant_name: str, income: float, loan_amount: float):
        self.id: int = 0
        self.applicant_name: str = applicant_name
        self.income: float = income
        self.loan_amount: float = loan_amount
        self.status: str = "PENDING"
