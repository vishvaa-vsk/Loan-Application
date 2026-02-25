Case Study: Loan Application & Approval
Management System API
Business Scenario
A fintech company (similar to Bajaj Finserv or LendingClub) wants to digitize its loan processing
workflow.
Currently:
• Loan applications are handled manually
• Status tracking is inconsistent
• Approvals are delayed
• No structured validation process exists
The company wants a backend API system to:
• Accept loan applications
• Validate eligibility
• Approve or reject loans
• Track loan status
• Maintain audit trail
Functional Requirements
Applicant Management
• Submit loan application
• View application status
Loan Processing
• Validate eligibility (business rule)
• Approve loan
• Reject loan
• List all applications
Business Rules
• Loan amount must not exceed eligibility limit
• Only pending applications can be approved or rejected
• Applicant must provide valid income details
Clean Architecture Design
Client (Web/Mobile)
 ↓
Controller (API Layer)
 ↓
Service Layer (Business Logic)
 ↓
Repository Layer (Data Access)
Enterprise Folder Structure (Clean Architecture)
loan_app/
│
├── app/
│ ├── main.py
│ │
│ ├── core/ # Application configuration
│ │ ├── config.py
│ │
│ ├── models/ # Database models
│ │ └── loan_model.py
│ │
│ ├── schemas/ # Request/Response validation
│ │ └── loan_schema.py
│ │
│ ├── repositories/ # Data access layer
│ │ └── loan_repository.py
│ │
│ ├── services/ # Business logic layer
│ │ └── loan_service.py
│ │
│ ├── controllers/ # API layer (routes)
│ │ └── loan_controller.py
│ │
│ ├── dependencies/ # Dependency Injection providers
│ │ └── loan_dependency.py
│ │
│ ├── middleware/ # Cross-cutting concerns
│ │ └── cors.py
│ │
├── requirements.txt
└── README.md
Layer Responsibilities (Very Important for
Interview)
1⃣ main.py
• Application entry point
• Creates FastAPI instance
• Registers middleware
• Includes routers
2⃣ core/
Used for:
• Environment configuration
• Environment variables
3⃣ models/
• Represents database tables
Example:
• LoanApplication table
4⃣ schemas/
• Pydantic models
• Input validation
• Response formatting
• Swagger documentation generation
Example:
• LoanCreate
• LoanResponse
• LoanStatusUpdate
5⃣ repositories/
• Handles database operations
• No business logic
• Pure CRUD operations
Example:
• create_loan()
• get_loan_by_id()
• update_status()
6⃣ services/
• Core business logic
• Eligibility validation
• State transition rules
• Business error handling
Example rules:
• Loan amount <= income × 10
• Only PENDING loans can be approved
• Cannot approve already approved loan
7⃣ controllers/
• HTTP endpoints
• Request parsing
• Calls service layer
• Returns response models
No business logic here.
8⃣ dependencies/
• FastAPI dependency injection functions
• Creates repository
• Injects service
• Allows swapping implementations
This enables:
• Easy testing
• Mock repositories
• DB replacement
9⃣ middleware/
• CORS configuration
Data Model Overview
LoanApplication Entity
API Samples
Base URL:
http://localhost:8000
Field Type Description
id Integer Unique ID
applicant_name String Applicant name
income Float Monthly income
loan_amount Float Requested loan
status String PENDING / APPROVED / REJECTED
Submit Loan Application
Endpoint
POST /loans
Request Body
{
 "applicant_name": "Rahul Kumar",
 "income": 50000,
 "loan_amount": 200000
}
Business Validation Rule
• Maximum eligible loan = income × 10
• If requested amount > eligibility → Reject automatically
Success Response (201 Created)
{
 "id": 1,
 "applicant_name": "Rahul Kumar",
 "income": 50000,
 "loan_amount": 200000,
 "status": "PENDING"
}
Get Loan Application by ID
Endpoint
GET /loans/{loan_id}
Example:
GET /loans/1
Success Response (200 OK)
{
 "id": 1,
 "applicant_name": "Rahul Kumar",
 "income": 50000,
 "loan_amount": 200000,
 "status": "PENDING"
}
Error Response (404 Not Found)
{
 "detail": "Loan application not found"
}
Get All Loan Applications
Endpoint
GET /loans
Success Response (200 OK)
[
 {
 "id": 1,
 "applicant_name": "Rahul Kumar",
 "loan_amount": 200000,
 "status": "PENDING"
 },
 {
 "id": 2,
 "applicant_name": "Anita Sharma",
 "loan_amount": 300000,
 "status": "APPROVED"
 }
]
Approve Loan
Endpoint
PUT /loans/{loan_id}/approve
Example:
PUT /loans/1/approve
Success Response
{
 "message": "Loan approved successfully",
 "status": "APPROVED"
}
Business Rule Violation
If loan amount exceeds eligibility:
{
 "detail": "Loan amount exceeds eligibility limit"
}
Status Code: 400
 Invalid Status Transition
If loan already approved/rejected:
{
 "detail": "Only pending loans can be approved"
}
Status Code: 400
Reject Loan
Endpoint
PUT /loans/{loan_id}/reject
Response
{
 "message": "Loan rejected",
 "status": "REJECTED"
}
HTTP Status Code Summary
Scenario Status Code
Loan created 201
Fetch success 200
Not found 404
Business validation failed 400
Invalid input 422