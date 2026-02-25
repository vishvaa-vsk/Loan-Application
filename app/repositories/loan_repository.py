from app.models.loan_model import LoanApplication
import app.core.db as db


class LoanRepository:

    def create(self, loan: LoanApplication) -> LoanApplication:
        db.id_counter += 1
        loan.id = db.id_counter
        db.loans_db[loan.id] = loan
        return loan

    def get_by_id(self, loan_id: int) -> LoanApplication | None:
        return db.loans_db.get(loan_id)

    def get_all(self) -> list[LoanApplication]:
        return list(db.loans_db.values())

    def update_status(self, loan_id: int, status: str) -> LoanApplication | None:
        loan = db.loans_db.get(loan_id)
        if loan:
            loan.status = status
        return loan
