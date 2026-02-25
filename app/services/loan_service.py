from fastapi import HTTPException
from app.models.loan_model import LoanApplication
from app.repositories.loan_repository import LoanRepository
from app.schemas.loan_schema import LoanCreate


class LoanService:

    def __init__(self, repository: LoanRepository):
        self.repository = repository

    def create_loan(self, data: LoanCreate) -> LoanApplication:
        eligibility_limit = data.income * 10
        if data.loan_amount > eligibility_limit:
            raise HTTPException(
                status_code=400,
                detail="Loan amount exceeds eligibility limit"
            )
        loan = LoanApplication(
            applicant_name=data.applicant_name,
            income=data.income,
            loan_amount=data.loan_amount
        )
        return self.repository.create(loan)

    def get_loan_by_id(self, loan_id: int) -> LoanApplication:
        loan = self.repository.get_by_id(loan_id)
        if not loan:
            raise HTTPException(status_code=404, detail="Loan application not found")
        return loan

    def get_all_loans(self) -> list[LoanApplication]:
        return self.repository.get_all()

    def approve_loan(self, loan_id: int) -> LoanApplication:
        loan = self.get_loan_by_id(loan_id)
        if loan.status != "PENDING":
            raise HTTPException(
                status_code=400,
                detail="Only pending loans can be approved"
            )
        updated_loan = self.repository.update_status(loan_id, "APPROVED")
        if not updated_loan:
            raise HTTPException(status_code=404, detail="Loan application not found")
        return updated_loan

    def reject_loan(self, loan_id: int) -> LoanApplication:
        loan = self.get_loan_by_id(loan_id)
        if loan.status != "PENDING":
            raise HTTPException(
                status_code=400,
                detail="Only pending loans can be rejected"
            )
        updated_loan = self.repository.update_status(loan_id, "REJECTED")
        if not updated_loan:
            raise HTTPException(status_code=404, detail="Loan application not found")
        return updated_loan
