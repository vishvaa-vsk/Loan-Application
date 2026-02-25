from fastapi import Depends
from app.repositories.loan_repository import LoanRepository
from app.services.loan_service import LoanService


def get_loan_repository() -> LoanRepository:
    return LoanRepository()


def get_loan_service(
    repository: LoanRepository = Depends(get_loan_repository),
) -> LoanService:
    return LoanService(repository)
