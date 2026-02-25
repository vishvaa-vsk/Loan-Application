from app.models.loan_model import LoanApplication

loans_db: dict[int, LoanApplication] = {}
id_counter: int = 0
