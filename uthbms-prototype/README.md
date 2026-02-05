# UTHBMS Prototype - University Travel & Hotel Booking Management System

## 🚀 Quick Start

### Prerequisites
- Python 3.8+
- pip

### Installation

1. **Clone/Navigate to project directory**
```bash
cd uthbms-prototype
```

2. **Create virtual environment**
```bash
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

3. **Install dependencies**
```bash
pip install -r requirements.txt
```

4. **Set up environment**
```bash
cp .env.example .env
# Edit .env if needed
```

5. **Run the application**
```bash
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000
```

6. **Access the API**
- API Docs (Swagger): http://localhost:8000/docs
- API Docs (ReDoc): http://localhost:8000/redoc
- API Base URL: http://localhost:8000/api

---

## 📚 What This Prototype Does

This is a **minimal viable prototype** that demonstrates:

### ✅ Implemented Features

1. **User Management**
   - User registration with roles (Student, Faculty, Staff, HOD, Dean, Finance, Admin)
   - Login with JWT authentication
   - Role-based access control

2. **Travel Request Management**
   - Create travel requests (draft mode)
   - Edit requests (only in draft)
   - Submit requests for approval
   - View own requests
   - View all requests (for approvers)

3. **Approval Workflow**
   - Multi-level approval system
   - HOD → Dean → Finance flow
   - Approvers can approve/reject with comments
   - View pending approvals

4. **Basic Authorization**
   - Students/Faculty can only see their requests
   - HOD/Dean/Finance can see all requests
   - Only owners can edit their requests

---

## 🧪 Testing the API

### Step 1: Register Users

**Register a Student:**
```bash
curl -X POST "http://localhost:8000/api/auth/register" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "student@university.edu",
    "username": "student1",
    "password": "password123",
    "full_name": "John Student",
    "role": "student",
    "department": "Computer Science"
  }'
```

**Register an HOD:**
```bash
curl -X POST "http://localhost:8000/api/auth/register" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "hod@university.edu",
    "username": "hod1",
    "password": "password123",
    "full_name": "Dr. Jane HOD",
    "role": "hod",
    "department": "Computer Science"
  }'
```

### Step 2: Login

```bash
curl -X POST "http://localhost:8000/api/auth/login" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=student1&password=password123"
```

**Save the access_token from response!**

### Step 3: Create Travel Request

```bash
curl -X POST "http://localhost:8000/api/travel-requests/" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "purpose": "Conference Attendance",
    "destination": "New Delhi",
    "travel_type": "domestic",
    "start_date": "2026-03-15T10:00:00",
    "end_date": "2026-03-18T18:00:00",
    "estimated_cost": 25000,
    "funding_source": "Department Research Grant",
    "project_code": "PROJ-2024-001",
    "advance_required": 15000
  }'
```

### Step 4: Submit Request

```bash
curl -X POST "http://localhost:8000/api/travel-requests/1/submit" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

### Step 5: View Requests

```bash
curl -X GET "http://localhost:8000/api/travel-requests/" \
  -H "Authorization: Bearer YOUR_ACCESS_TOKEN"
```

---

## 🔑 API Endpoints

### Authentication
- `POST /api/auth/register` - Register new user
- `POST /api/auth/login` - Login and get token
- `GET /api/auth/me` - Get current user info

### Travel Requests
- `POST /api/travel-requests/` - Create new request
- `GET /api/travel-requests/` - List requests
- `GET /api/travel-requests/{id}` - Get specific request
- `PUT /api/travel-requests/{id}` - Update request (draft only)
- `POST /api/travel-requests/{id}/submit` - Submit for approval
- `DELETE /api/travel-requests/{id}` - Delete request (draft only)

### Approvals
- `GET /api/approvals/pending` - Get pending approvals
- `PUT /api/approvals/{id}` - Approve/reject request
- `GET /api/approvals/request/{request_id}` - Get approvals for request

---

## 🎯 User Roles & Permissions

| Role | Can Create Requests | Can Approve | Can View All |
|------|---------------------|-------------|--------------|
| Student | ✅ | ❌ | ❌ |
| Faculty | ✅ | ❌ | ❌ |
| Staff | ✅ | ❌ | ❌ |
| HOD | ✅ | ✅ | ✅ |
| Dean | ✅ | ✅ | ✅ |
| Finance | ✅ | ✅ | ✅ |
| Admin | ✅ | ✅ | ✅ |

---

## 📊 Database Schema

### Users
- id, email, username, password, full_name, role, department

### Travel Requests
- id, user_id, purpose, destination, travel_type, dates, costs, status

### Approvals
- id, travel_request_id, approver_id, status, comments, approval_level

### Bookings
- id, travel_request_id, booking_type, provider, cost, status

---

## 🚧 What's NOT Implemented (Future)

- GDS/API integration for real flight/hotel booking
- Budget validation against ERP
- Payment processing
- Settlement & reimbursement
- Local transport management
- Email/SMS notifications
- Advanced reporting dashboards
- Policy engine
- File uploads (receipts, tickets)

---

## 💡 Next Steps for Your Team

1. **Test this prototype** - Click through the API docs
2. **Identify gaps** - What's missing from your requirements?
3. **Prioritize features** - Which features are critical for MVP?
4. **Review workflow** - Does the approval flow match your needs?
5. **Discuss integrations** - Which systems need to be integrated first?

---

## 🛠️ Tech Stack

- **Framework:** FastAPI
- **Database:** SQLite (can be changed to PostgreSQL)
- **Authentication:** JWT (OAuth2)
- **ORM:** SQLAlchemy
- **Validation:** Pydantic

---

## 📝 Notes for Development

- Database is automatically created on first run
- All passwords are hashed with bcrypt
- JWT tokens expire in 30 minutes
- CORS is open for development (restrict in production)
- SQLite is used for simplicity (use PostgreSQL in production)

---

## 🐛 Common Issues

**"Module not found" error:**
```bash
pip install -r requirements.txt
```

**"Database is locked" error:**
- SQLite issue, restart the server

**"Could not validate credentials:**
- Token expired, login again

---

## 📞 Questions for Stakeholders

When presenting this prototype, ask:

1. **Workflow:** Is the approval flow correct? (HOD → Dean → Finance)
2. **Roles:** Are these user roles sufficient?
3. **Data:** What other fields are needed in travel requests?
4. **Policies:** What travel policies need to be enforced?
5. **Integrations:** Which external systems are critical?
6. **Reports:** What reports/dashboards do you need?
