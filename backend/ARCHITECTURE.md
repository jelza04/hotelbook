# System Architecture

## Current Implementation (Prototype)

```
┌─────────────────────────────────────────────────────────┐
│                     CLIENT LAYER                         │
├─────────────────────────────────────────────────────────┤
│  Browser (Swagger UI)  │  Mobile App  │  Web Frontend   │
└────────────────┬────────────────────────────────────────┘
                 │
                 │ HTTP/REST API
                 │ (JSON)
                 │
┌────────────────▼────────────────────────────────────────┐
│                   FASTAPI BACKEND                        │
├─────────────────────────────────────────────────────────┤
│                                                          │
│  ┌──────────────────────────────────────────────────┐  │
│  │           API ENDPOINTS (Routes)                 │  │
│  ├──────────────────────────────────────────────────┤  │
│  │  • /api/auth/register      - User Registration   │  │
│  │  • /api/auth/login         - JWT Authentication  │  │
│  │  • /api/travel-requests    - CRUD Operations     │  │
│  │  • /api/approvals          - Workflow Management │  │
│  └──────────────────────────────────────────────────┘  │
│                           │                              │
│                           ▼                              │
│  ┌──────────────────────────────────────────────────┐  │
│  │         BUSINESS LOGIC LAYER                     │  │
│  ├──────────────────────────────────────────────────┤  │
│  │  • Authentication (JWT, Password Hash)           │  │
│  │  • Authorization (Role-Based Access)             │  │
│  │  • Request Validation (Pydantic Schemas)         │  │
│  │  • Workflow Engine (Approval Routing)            │  │
│  └──────────────────────────────────────────────────┘  │
│                           │                              │
│                           ▼                              │
│  ┌──────────────────────────────────────────────────┐  │
│  │         DATABASE ACCESS LAYER (ORM)              │  │
│  ├──────────────────────────────────────────────────┤  │
│  │  • SQLAlchemy Models                             │  │
│  │  • Query Building                                │  │
│  │  • Transaction Management                        │  │
│  └──────────────────────────────────────────────────┘  │
└────────────────┬────────────────────────────────────────┘
                 │
                 │ SQL Queries
                 │
┌────────────────▼────────────────────────────────────────┐
│                    DATABASE LAYER                        │
├─────────────────────────────────────────────────────────┤
│  SQLite Database (uthbms.db)                            │
│                                                          │
│  Tables:                                                 │
│  • users            - User accounts and roles            │
│  • travel_requests  - Travel request details             │
│  • approvals        - Approval workflow tracking         │
│  • bookings         - Flight/hotel bookings              │
└─────────────────────────────────────────────────────────┘
```

## Future Architecture (Full System)

```
┌─────────────────────────────────────────────────────────┐
│                     CLIENT LAYER                         │
├─────────────────────────────────────────────────────────┤
│  React/Vue/Angular  │  Mobile Apps  │  Admin Dashboard  │
└────────────────┬────────────────────────────────────────┘
                 │
                 │ HTTPS/REST API + WebSocket (Real-time)
                 │
┌────────────────▼────────────────────────────────────────┐
│              API GATEWAY / LOAD BALANCER                 │
└────────────────┬────────────────────────────────────────┘
                 │
┌────────────────▼────────────────────────────────────────┐
│                 FASTAPI BACKEND (CLUSTER)                │
├─────────────────────────────────────────────────────────┤
│                                                          │
│  Core Services:                                          │
│  ├─ Auth Service          (JWT, SSO Integration)        │
│  ├─ Travel Service        (Request Management)          │
│  ├─ Approval Service      (Workflow Engine)             │
│  ├─ Booking Service       (GDS Integration)             │
│  ├─ Payment Service       (Gateway Integration)         │
│  ├─ Notification Service  (Email/SMS)                   │
│  └─ Reporting Service     (Analytics)                   │
│                                                          │
└─┬─────────┬──────────┬────────────┬───────────┬────────┘
  │         │          │            │           │
  │         │          │            │           │
┌─▼─────┐ ┌▼──────┐ ┌▼────────┐ ┌▼───────┐ ┌▼─────────┐
│       │ │       │ │         │ │        │ │          │
│ Post  │ │ Cache │ │ Message │ │ File   │ │ Search   │
│ greSQL│ │ Redis │ │ Queue   │ │ Storage│ │ Engine   │
│       │ │       │ │ RabbitMQ│ │ S3/Min │ │ ElasticS │
└───────┘ └───────┘ └─────────┘ └────────┘ └──────────┘
                                                           
┌─────────────────────────────────────────────────────────┐
│              EXTERNAL INTEGRATIONS                       │
├─────────────────────────────────────────────────────────┤
│                                                          │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐ │
│  │   GDS APIs   │  │ University   │  │   Payment    │ │
│  │              │  │   ERP/HRIS   │  │   Gateway    │ │
│  │ • Amadeus    │  │              │  │              │ │
│  │ • Sabre      │  │ • SAP        │  │ • Razorpay   │ │
│  │ • Travelport │  │ • Oracle     │  │ • Stripe     │ │
│  └──────────────┘  └──────────────┘  └──────────────┘ │
│                                                          │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐ │
│  │   Email/SMS  │  │  SSO/LDAP    │  │   Banking    │ │
│  │              │  │              │  │   APIs       │ │
│  │ • SendGrid   │  │ • Active Dir │  │              │ │
│  │ • Twilio     │  │ • Google     │  │ • NEFT/IMPS  │ │
│  └──────────────┘  └──────────────┘  └──────────────┘ │
└─────────────────────────────────────────────────────────┘
```

## Data Flow Examples

### 1. User Registration Flow
```
User → Register Form → POST /api/auth/register
                            ↓
                       Validate Data (Pydantic)
                            ↓
                       Hash Password (bcrypt)
                            ↓
                       Save to Database
                            ↓
                       Return User Info
                            ↓
User ← JSON Response ← API
```

### 2. Travel Request Submission Flow
```
User → Create Request → POST /api/travel-requests
                            ↓
                       Validate (dates, budget)
                            ↓
                       Save as DRAFT
                            ↓
                       Return Request ID
                            ↓
User → Submit → POST /api/travel-requests/{id}/submit
                            ↓
                       Change Status to PENDING
                            ↓
                       Create Approval Records
                            ↓
                       Determine Approvers (based on rules)
                            ↓
                       Notify Approvers (Email/SMS)
                            ↓
                       Return Updated Request
```

### 3. Approval Flow
```
HOD → View Pending → GET /api/approvals/pending
                            ↓
                       Query Approvals (WHERE approver_id = HOD)
                            ↓
                       Return List
                            ↓
HOD → Approve → PUT /api/approvals/{id}
                            ↓
                       Update Approval Status
                            ↓
                       Check if all approvals done
                            ↓
                       Update Travel Request Status
                            ↓
                       Notify Next Approver / User
                            ↓
                       Return Updated Approval
```

### 4. Booking Flow (Future)
```
User → Search Flights → POST /api/bookings/search
                            ↓
                       Call GDS API (Amadeus)
                            ↓
                       Cache Results (Redis)
                            ↓
                       Apply Policies (class restrictions)
                            ↓
                       Return Filtered Options
                            ↓
User → Book → POST /api/bookings
                            ↓
                       Validate Budget
                            ↓
                       Create Booking Record
                            ↓
                       Call GDS API (Book)
                            ↓
                       Process Payment
                            ↓
                       Update Request Status
                            ↓
                       Send Confirmation (Email)
                            ↓
                       Return Booking Details
```

## Database Schema

```
┌─────────────────────┐
│       USERS         │
├─────────────────────┤
│ • id (PK)           │
│ • email             │
│ • username          │
│ • hashed_password   │
│ • full_name         │
│ • role              │◄──────┐
│ • department        │       │
│ • is_active         │       │
│ • created_at        │       │
└─────────┬───────────┘       │
          │                   │
          │ 1:N               │ N:1
          │                   │
┌─────────▼───────────┐       │
│  TRAVEL_REQUESTS    │       │
├─────────────────────┤       │
│ • id (PK)           │       │
│ • user_id (FK)      │───────┘
│ • purpose           │
│ • destination       │
│ • travel_type       │
│ • start_date        │
│ • end_date          │
│ • estimated_cost    │
│ • funding_source    │
│ • project_code      │
│ • advance_required  │
│ • status            │◄──────┐
│ • created_at        │       │
│ • updated_at        │       │
└─────────┬───────────┘       │
          │                   │
          │ 1:N               │
          │                   │
          ├───────────────────┤
          │                   │
┌─────────▼───────────┐ ┌─────▼───────────┐
│    APPROVALS        │ │    BOOKINGS     │
├─────────────────────┤ ├─────────────────┤
│ • id (PK)           │ │ • id (PK)       │
│ • travel_req_id(FK) │ │ • travel_req(FK)│
│ • approver_id (FK)  │ │ • booking_type  │
│ • status            │ │ • provider      │
│ • comments          │ │ • reference     │
│ • approval_level    │ │ • from/to       │
│ • created_at        │ │ • departure     │
│ • updated_at        │ │ • arrival       │
└─────────────────────┘ │ • cost          │
                        │ • status        │
                        └─────────────────┘
```

## Security Architecture

```
┌─────────────────────────────────────────────────┐
│                  SECURITY LAYERS                 │
├─────────────────────────────────────────────────┤
│                                                  │
│  Layer 1: NETWORK                                │
│  ├─ HTTPS/TLS encryption                        │
│  ├─ Firewall rules                              │
│  └─ DDoS protection                             │
│                                                  │
│  Layer 2: AUTHENTICATION                         │
│  ├─ JWT tokens (stateless)                      │
│  ├─ Password hashing (bcrypt)                   │
│  ├─ SSO integration (future)                    │
│  └─ Multi-factor auth (future)                  │
│                                                  │
│  Layer 3: AUTHORIZATION                          │
│  ├─ Role-Based Access Control (RBAC)            │
│  ├─ Resource-level permissions                  │
│  └─ Department-based filtering                  │
│                                                  │
│  Layer 4: DATA                                   │
│  ├─ Encrypted at rest                           │
│  ├─ Encrypted in transit                        │
│  ├─ Sensitive data masking                      │
│  └─ Audit logging                               │
│                                                  │
│  Layer 5: APPLICATION                            │
│  ├─ Input validation (Pydantic)                 │
│  ├─ SQL injection prevention (ORM)              │
│  ├─ Rate limiting                               │
│  └─ CORS policy                                 │
│                                                  │
└─────────────────────────────────────────────────┘
```

## Deployment Architecture (Future)

```
┌─────────────────────────────────────────────────┐
│                 PRODUCTION                       │
├─────────────────────────────────────────────────┤
│                                                  │
│  ┌──────────────┐    ┌──────────────┐          │
│  │   Region 1   │    │   Region 2   │          │
│  │              │    │              │          │
│  │ Load Balancer│    │ Load Balancer│          │
│  │      │       │    │      │       │          │
│  │  ┌───▼───┐   │    │  ┌───▼───┐   │          │
│  │  │ App 1 │   │    │  │ App 3 │   │          │
│  │  ├───────┤   │    │  ├───────┤   │          │
│  │  │ App 2 │   │    │  │ App 4 │   │          │
│  │  └───┬───┘   │    │  └───┬───┘   │          │
│  │      │       │    │      │       │          │
│  │  ┌───▼───────┴────┴──────▼───┐   │          │
│  │  │   Distributed Database    │   │          │
│  │  │   (Primary + Replicas)    │   │          │
│  │  └───────────────────────────┘   │          │
│  └──────────────┘    └──────────────┘          │
└─────────────────────────────────────────────────┘
```

This architecture ensures:
- High availability (99.9% uptime)
- Scalability (handle 5,000+ concurrent users)
- Security (multiple layers)
- Performance (sub-3-second responses)
- Maintainability (clear separation of concerns)
