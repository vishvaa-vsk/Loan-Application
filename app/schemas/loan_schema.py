from pydantic import BaseModel
from typing import Literal


class LoanCreate(BaseModel):
    applicant_name: str
    income: float
    loan_amount: float


class LoanResponse(BaseModel):
    id: int
    applicant_name: str
    income: float
    loan_amount: float
    status: str


class LoanSummaryResponse(BaseModel):
    id: int
    applicant_name: str
    loan_amount: float
    status: str


class LoanStatusResponse(BaseModel):
    message: str
    status: Literal["APPROVED", "REJECTED"]
