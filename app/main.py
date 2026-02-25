from fastapi import FastAPI
from app.controllers.loan_controller import router as loan_router
from app.middleware.cors import add_cors_middleware

app = FastAPI(title="Loan Application & Approval Management System")

add_cors_middleware(app)

app.include_router(loan_router)
