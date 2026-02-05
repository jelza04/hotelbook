# 🚀 QUICK START GUIDE (For Beginners)

## What You Have Now

A working FastAPI backend for a University Travel Management System with:
- ✅ User registration and login
- ✅ Travel request creation and management
- ✅ Multi-level approval workflow
- ✅ Role-based access control

## How to Run This (Step by Step)

### Step 1: Install Python Packages

Open your terminal/command prompt in the project folder and run:

```bash
pip install -r requirements.txt
```

This installs FastAPI and all the libraries you need.

### Step 2: Start the Server

```bash
uvicorn app.main:app --reload
```

You should see:
```
INFO:     Uvicorn running on http://127.0.0.1:8000
INFO:     Application startup complete.
```

### Step 3: Open the Interactive API Documentation

Open your browser and go to:
```
http://localhost:8000/docs
```

This shows you ALL the API endpoints with a "Try it out" button!

### Step 4: Try It Out!

**In the browser (Swagger UI):**

1. **Register a user:**
   - Click on `POST /api/auth/register`
   - Click "Try it out"
   - Fill in the form:
     ```json
     {
       "email": "john@university.edu",
       "username": "john",
       "password": "password123",
       "full_name": "John Doe",
       "role": "student",
       "department": "Computer Science"
     }
     ```
   - Click "Execute"

2. **Login:**
   - Click on `POST /api/auth/login`
   - Enter username: `john` and password: `password123`
   - Click "Execute"
   - **COPY the access_token from the response!**

3. **Authorize:**
   - Click the green "Authorize" button at the top
   - Paste your token
   - Click "Authorize"
   - Now you're logged in for all requests!

4. **Create a travel request:**
   - Click on `POST /api/travel-requests/`
   - Try it out and fill in the form
   - Execute!

## Understanding the Code

### Where to Look First

1. **app/main.py** - Start here. This is where everything begins.
2. **app/api/auth.py** - See how login works
3. **app/api/travel_requests.py** - See how travel requests work
4. **app/models/user.py** - See the database structure

### Key Files Explained

```python
# app/main.py - The main application
app = FastAPI()  # Creates the web app
app.include_router(auth.router)  # Adds login/register routes

# app/models/user.py - Database table definition
class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True)
    email = Column(String, unique=True)
    # etc...

# app/schemas/user.py - What the API expects/returns
class UserCreate(BaseModel):
    email: EmailStr
    username: str
    password: str
    # etc...

# app/api/auth.py - The actual endpoints
@router.post("/register")
def register(user: UserCreate, db: Session):
    # Create user in database
    # Return user info
```

## What Each Folder Does

- **app/api/** - Your API endpoints (the URLs people call)
- **app/models/** - Your database tables
- **app/schemas/** - Data validation (what goes in/out)
- **app/core/** - Security stuff (passwords, tokens)
- **app/db/** - Database connection

## Common FastAPI Patterns

### Creating an Endpoint

```python
@router.post("/something")  # POST request to /something
def create_something(
    data: SomeSchema,  # What you receive
    current_user: User = Depends(get_current_active_user),  # Who's logged in
    db: Session = Depends(get_db)  # Database connection
):
    # Do something with data
    # Save to database
    return {"message": "Success"}
```

### Getting from Database

```python
# Get one
user = db.query(User).filter(User.id == 1).first()

# Get all
users = db.query(User).all()

# Get with filter
requests = db.query(TravelRequest).filter(
    TravelRequest.status == "pending"
).all()
```

### Saving to Database

```python
# Create new
new_user = User(email="test@test.com", username="test")
db.add(new_user)
db.commit()
db.refresh(new_user)  # Get the saved version with ID

# Update existing
user.email = "newemail@test.com"
db.commit()

# Delete
db.delete(user)
db.commit()
```

## Testing Without Browser

You can also use curl or the test script:

```bash
python test_api.py
```

This will automatically:
- Register users
- Create travel requests
- Test the approval flow

## What to Do Next

### For Your Demo:
1. ✅ Run the server
2. ✅ Show the Swagger UI (http://localhost:8000/docs)
3. ✅ Register different users (student, HOD, dean)
4. ✅ Create a travel request as student
5. ✅ Approve it as HOD
6. ✅ Show how different roles see different things

### To Extend This:
1. **Add more fields** to travel requests (passport number, visa info, etc.)
2. **Add flight/hotel search** (mock data for now)
3. **Add email notifications** (print to console for now)
4. **Add budget checking** (simple calculation)
5. **Add reports** (count requests by status)

## Common Questions

**Q: Where is the database?**
A: It's a file called `uthbms.db` created automatically when you first run the app.

**Q: How do I reset the database?**
A: Delete `uthbms.db` and restart the server.

**Q: How do I add a new field to travel requests?**
A: 
1. Add to `app/models/travel_request.py` (database)
2. Add to `app/schemas/travel_request.py` (API)
3. Delete `uthbms.db` to recreate tables

**Q: How do I add a new endpoint?**
A: Add a function with `@router.post()` or `@router.get()` in the appropriate file in `app/api/`

**Q: What's that Depends() thing?**
A: It's FastAPI's way of saying "before running this function, run this other function first" (like checking if user is logged in)

## Need Help?

- Check the FastAPI docs: https://fastapi.tiangolo.com
- Check SQLAlchemy docs: https://docs.sqlalchemy.org
- The `/docs` endpoint is your friend - it shows all available endpoints!

## Tips for Your Team Meeting

1. **Show the interactive docs** - Non-technical people love clicking "Try it out"
2. **Walk through a complete flow** - Register → Login → Create → Approve
3. **Explain what's NOT there yet** - Payment, real flight booking, etc.
4. **Ask questions** - "Does this approval flow match your process?"
5. **Take notes** - What features do they want first?

---

Good luck! 🎉
