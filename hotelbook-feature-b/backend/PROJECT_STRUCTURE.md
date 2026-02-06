# Project Structure

```
uthbms-prototype/
├── app/
│   ├── __init__.py
│   ├── main.py                    # FastAPI application entry point
│   │
│   ├── api/                       # API route handlers
│   │   ├── __init__.py
│   │   ├── auth.py                # Authentication endpoints (register, login)
│   │   ├── travel_requests.py    # Travel request CRUD operations
│   │   └── approvals.py           # Approval workflow endpoints
│   │
│   ├── core/                      # Core utilities
│   │   ├── __init__.py
│   │   └── security.py            # JWT, password hashing, auth dependencies
│   │
│   ├── db/                        # Database configuration
│   │   ├── __init__.py
│   │   └── database.py            # SQLAlchemy setup, session management
│   │
│   ├── models/                    # Database models (SQLAlchemy)
│   │   ├── __init__.py
│   │   ├── user.py                # User table, UserRole enum
│   │   ├── travel_request.py     # TravelRequest table, enums
│   │   ├── approval.py            # Approval table
│   │   └── booking.py             # Booking table (for future)
│   │
│   ├── schemas/                   # Pydantic schemas (API contracts)
│   │   ├── __init__.py
│   │   ├── user.py                # UserCreate, UserResponse, Token
│   │   ├── travel_request.py     # TravelRequestCreate, Response, Update
│   │   └── approval.py            # ApprovalCreate, Response, Update
│   │
│   └── services/                  # Business logic (future)
│       └── __init__.py
│
├── .env                           # Environment variables (not in git)
├── .env.example                   # Environment template
├── requirements.txt               # Python dependencies
├── test_api.py                    # Automated test script
└── README.md                      # Documentation

Database (auto-generated):
└── uthbms.db                      # SQLite database file
```

## File Purposes

### Core Files
- **app/main.py**: The main FastAPI app, includes all routers
- **app/db/database.py**: Database connection, session management
- **app/core/security.py**: Authentication, JWT, password hashing

### Models (Database Tables)
- **app/models/user.py**: Users with roles (student, faculty, hod, etc.)
- **app/models/travel_request.py**: Travel requests with status tracking
- **app/models/approval.py**: Multi-level approval workflow
- **app/models/booking.py**: Flight/hotel bookings (placeholder)

### Schemas (API Contracts)
- **app/schemas/user.py**: Request/response formats for users
- **app/schemas/travel_request.py**: Request/response for travel
- **app/schemas/approval.py**: Request/response for approvals

### API Routes
- **app/api/auth.py**: POST /register, /login, GET /me
- **app/api/travel_requests.py**: CRUD for travel requests
- **app/api/approvals.py**: Approval actions

## Data Flow

1. **User Registration** → User model → Database
2. **Login** → Verify password → Generate JWT token
3. **Create Request** → TravelRequest model → Database (status: draft)
4. **Submit Request** → Status: pending → Create Approval records
5. **Approve/Reject** → Update Approval → Update Request status
6. **All endpoints** → Check JWT → Verify role → Execute

## Key Concepts

### Authentication Flow
```
Login → Verify credentials → Generate JWT → Return token
Token → Extract username → Query DB → Return User object
```

### Authorization
- Students/Faculty: Can only see their own requests
- HOD/Dean/Finance: Can see all requests and approve them
- Admin: Full access

### Approval Workflow
```
Draft → Pending → HOD Approval → Dean Approval → Finance Approval → Approved
                                    ↓
                                Rejected (at any level)
```

### Database Relationships
```
User (1) ----< (many) TravelRequest
TravelRequest (1) ----< (many) Approval
TravelRequest (1) ----< (many) Booking
User (1) ----< (many) Approval (as approver)
```
