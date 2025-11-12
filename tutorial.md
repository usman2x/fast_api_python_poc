# FastAPI Project Tutorial

A beginner-friendly guide to understanding the tools and technologies used in this FastAPI project.

## Table of Contents

1. [Core Technologies](#core-technologies)
2. [Python Packages](#python-packages)
3. [Project Structure](#project-structure)
4. [Key Concepts](#key-concepts)
5. [How It All Works Together](#how-it-all-works-together)

---

## Core Technologies

### Python 3.11.7
**What it is:** Python is the programming language used to build this project.

**Why 3.11.7:** This is a specific version of Python. Using a specific version ensures consistency across different environments and prevents compatibility issues.

### FastAPI
**What it is:** FastAPI is a modern, fast web framework for building APIs (Application Programming Interfaces) with Python.

**Key Features:**
- **Automatic API Documentation:** Creates interactive docs at `/docs` automatically
- **Type Hints:** Uses Python type hints for validation and documentation
- **Fast:** One of the fastest Python frameworks available
- **Easy to Use:** Simple syntax, easy to learn

**Example:**
```python
from fastapi import FastAPI

app = FastAPI()

@app.get("/")
def read_root():
    return {"message": "Hello World"}
```

### PostgreSQL
**What it is:** PostgreSQL is a powerful, open-source relational database management system (RDBMS).

**Why use it:**
- Stores data in tables with relationships
- Very reliable and widely used
- Supports complex queries
- Great for production applications

**In this project:** We use PostgreSQL to store user data (usernames, emails, passwords, roles).

---

## Python Packages

### FastAPI (`fastapi`)
**Purpose:** The main web framework for building the API.

**What it does:**
- Handles HTTP requests (GET, POST, PUT, DELETE)
- Validates incoming data
- Generates API documentation
- Converts Python objects to JSON automatically

**Example usage:**
```python
from fastapi import FastAPI, Depends

app = FastAPI()

@app.get("/items/{item_id}")
def get_item(item_id: int):
    return {"item_id": item_id}
```

### Uvicorn (`uvicorn`)
**Purpose:** ASGI (Asynchronous Server Gateway Interface) server that runs your FastAPI application.

**What it does:**
- Runs your FastAPI app
- Handles HTTP requests
- Manages connections efficiently

**How to use:**
```bash
uvicorn app.main:app --reload
```
- `app.main:app` = import `app` from `app/main.py`
- `--reload` = automatically restart server when code changes

### SQLAlchemy (`sqlalchemy`)
**Purpose:** Object-Relational Mapping (ORM) library. It's a tool that lets you interact with databases using Python code instead of SQL queries.

**What it does:**
- Maps Python classes to database tables
- Converts Python objects to database records
- Handles database connections
- Provides a database-agnostic interface

**Example:**
```python
from sqlalchemy import Column, Integer, String
from app.database import Base

class User(Base):
    __tablename__ = "users"
    
    id = Column(Integer, primary_key=True)
    name = Column(String, nullable=False)
```
This creates a `users` table in the database with `id` and `name` columns.

### Alembic (`alembic`)
**Purpose:** Database migration tool. It helps you manage changes to your database schema over time.

**What it does:**
- Creates migration scripts when you change your models
- Applies changes to the database in a controlled way
- Tracks database version history
- Allows you to rollback changes if needed

**Why use it:**
- Instead of manually changing the database, Alembic tracks all changes
- You can apply changes to production databases safely
- Team members can sync their databases easily

**Common commands:**
```bash
# Create a migration after changing models
alembic revision --autogenerate -m "Add user table"

# Apply migrations to database
alembic upgrade head

# Rollback last migration
alembic downgrade -1
```

### Pydantic (`pydantic`)
**Purpose:** Data validation library using Python type hints.

**What it does:**
- Validates incoming data (from API requests)
- Converts data types automatically
- Provides clear error messages
- Generates JSON schemas

**Example:**
```python
from pydantic import BaseModel, EmailStr

class UserCreate(BaseModel):
    email: EmailStr  # Validates that it's a valid email
    username: str
    password: str
```
If someone sends invalid data, Pydantic automatically returns an error.

### Pydantic Settings (`pydantic-settings`)
**Purpose:** Extension of Pydantic for managing application settings and environment variables.

**What it does:**
- Reads configuration from environment variables
- Loads settings from `.env` files
- Validates configuration values
- Provides type-safe settings

**Example:**
```python
from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str
    SECRET_KEY: str
    
    class Config:
        env_file = ".env"

settings = Settings()
```

### Email Validator (`email-validator`)
**Purpose:** Validates email addresses.

**What it does:**
- Checks if an email address is valid
- Validates email format
- Can check if email domain exists (optional)

**Used with:** Pydantic's `EmailStr` type to validate email fields in schemas.

### Python JOSE (`python-jose`)
**Purpose:** Library for creating and verifying JWT (JSON Web Tokens).

**What it does:**
- Creates JWT tokens for authentication
- Verifies JWT tokens
- Handles token expiration
- Encodes/decodes token data

**How it works:**
1. User logs in with username/password
2. Server creates a JWT token containing user info
3. Client sends token with each request
4. Server verifies token to authenticate user

**Example:**
```python
from jose import jwt

# Create token
token = jwt.encode({"user_id": 123}, "secret_key", algorithm="HS256")

# Verify token
payload = jwt.decode(token, "secret_key", algorithms=["HS256"])
```

### Passlib (`passlib`)
**Purpose:** Password hashing library.

**What it does:**
- Hashes passwords securely (never store plain passwords!)
- Verifies passwords against hashes
- Uses bcrypt algorithm (industry standard)

**Why hash passwords:**
- If database is compromised, passwords are still safe
- One-way encryption (can't reverse the hash)
- Even same password produces different hashes

**Example:**
```python
from passlib.context import CryptContext

pwd_context = CryptContext(schemes=["bcrypt"])

# Hash password
hashed = pwd_context.hash("mypassword")

# Verify password
is_valid = pwd_context.verify("mypassword", hashed)
```

### psycopg2-binary (`psycopg2-binary`)
**Purpose:** PostgreSQL database adapter for Python.

**What it does:**
- Connects Python to PostgreSQL database
- Executes SQL queries
- Handles database communication

**Note:** The `-binary` version includes pre-compiled binaries, making installation easier.

### python-dotenv (`python-dotenv`)
**Purpose:** Loads environment variables from `.env` files.

**What it does:**
- Reads `.env` file
- Loads variables into environment
- Keeps sensitive data (passwords, keys) out of code

**Example `.env` file:**
```
DATABASE_URL=postgresql://user:pass@localhost/db
SECRET_KEY=my-secret-key
```

---

## Project Structure

```
fast-api-crud/
├── app/
│   ├── __init__.py              # Makes app a Python package
│   ├── main.py                  # FastAPI application entry point
│   ├── database.py              # Database connection configuration
│   ├── core/                    # Core configuration and utilities
│   │   ├── config.py            # Application settings
│   │   └── security.py          # Password hashing, JWT tokens
│   ├── models/                  # SQLAlchemy database models
│   │   └── user.py              # User table definition
│   ├── schemas/                 # Pydantic schemas (data validation)
│   │   └── user.py              # User data schemas
│   ├── crud/                    # Database operations (Create, Read, Update, Delete)
│   │   └── user.py              # User database operations
│   └── routers/                 # API route handlers
│       └── auth.py              # Authentication routes (login, signup)
├── alembic/                     # Database migration files
│   ├── env.py                   # Alembic configuration
│   └── versions/                # Migration history
├── alembic.ini                  # Alembic configuration file
├── requirements.txt             # Python package dependencies
└── README.md                    # Project documentation
```

### Understanding Each Directory

#### `app/core/`
**Purpose:** Core application configuration and shared utilities.

- **`config.py`:** Contains all application settings (database URL, secret keys, etc.)
- **`security.py`:** Handles password hashing and JWT token creation/verification

#### `app/models/`
**Purpose:** Defines database tables using SQLAlchemy.

- **`user.py`:** Defines the `users` table structure
- Maps Python classes to database tables
- Defines columns, data types, relationships

#### `app/schemas/`
**Purpose:** Defines data validation rules using Pydantic.

- **`user.py`:** Defines what data is expected in API requests/responses
- Validates incoming data
- Defines API request/response formats

**Difference between Models and Schemas:**
- **Models:** Database structure (what's stored in DB)
- **Schemas:** API data format (what API accepts/returns)

#### `app/crud/`
**Purpose:** Contains database operations (Create, Read, Update, Delete).

- **`user.py`:** Functions to interact with user data in database
- Examples: `create_user()`, `get_user_by_username()`, `get_user_by_email()`

#### `app/routers/`
**Purpose:** Defines API endpoints (URLs that clients can call).

- **`auth.py`:** Handles authentication endpoints
  - `POST /api/v1/auth/signup` - Register new user
  - `POST /api/v1/auth/login` - Login user
  - `GET /api/v1/auth/me` - Get current user info

#### `alembic/`
**Purpose:** Database migration files and configuration.

- **`versions/`:** Contains migration scripts
- Each migration file represents a change to the database structure
- Allows you to version control database changes

---

## Key Concepts

### 1. API Endpoints
**What it is:** URLs that your application exposes for clients to interact with.

**Example:**
- `POST /api/v1/auth/signup` - Create a new user
- `POST /api/v1/auth/login` - Authenticate a user
- `GET /api/v1/auth/me` - Get current user information

### 2. Request/Response Cycle
```
Client (Browser/App) 
    → Sends HTTP Request 
    → FastAPI receives request 
    → Validates data (Pydantic) 
    → Processes request (routers) 
    → Interacts with database (CRUD) 
    → Returns JSON Response 
    → Client receives response
```

### 3. Dependency Injection
**What it is:** FastAPI's way of managing dependencies (like database connections).

**Example:**
```python
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@app.get("/users")
def get_users(db: Session = Depends(get_db)):
    # db is automatically provided by FastAPI
    users = db.query(User).all()
    return users
```

**Benefits:**
- Automatic database connection management
- Reusable code
- Easy testing (can mock dependencies)

### 4. Authentication Flow
```
1. User sends username/password → POST /api/v1/auth/login
2. Server validates credentials
3. Server creates JWT token
4. Server returns token to client
5. Client stores token
6. Client sends token with each request (in Authorization header)
7. Server verifies token
8. Server processes request
```

### 5. Password Security
```
User Password: "mypassword123"
    ↓
Hashed (bcrypt): "$2b$12$LQv3c1yqBWVHxkd0LHAkCOYz6TtxMQJqhN8/LewY5GyY..."
    ↓
Stored in Database (never store plain password!)
```

When user logs in:
```
Input Password: "mypassword123"
    ↓
Compare with stored hash
    ↓
If matches → Login successful
If doesn't match → Login failed
```

### 6. Database Migrations
**What it is:** Version control for your database structure.

**Process:**
1. Change your model (e.g., add a new column)
2. Create migration: `alembic revision --autogenerate -m "Add email column"`
3. Review migration file
4. Apply migration: `alembic upgrade head`
5. Database is updated

**Benefits:**
- Track all database changes
- Apply changes consistently across environments
- Rollback changes if needed
- Team members can sync databases easily

---

## How It All Works Together

### Example: User Signup Flow

1. **Client sends request:**
   ```json
   POST /api/v1/auth/signup
   {
     "email": "user@example.com",
     "username": "johndoe",
     "password": "secret123",
     "role": "admin"
   }
   ```

2. **FastAPI receives request:**
   - Router (`app/routers/auth.py`) handles the request
   - Validates data using Pydantic schema (`UserCreate`)

3. **Data validation:**
   - Pydantic checks if email is valid
   - Checks if required fields are present
   - Validates data types

4. **Database operations:**
   - CRUD function (`create_user`) is called
   - Checks if username/email already exists
   - Hashes password using Passlib
   - Creates user record in database using SQLAlchemy

5. **Response:**
   ```json
   {
     "id": 1,
     "email": "user@example.com",
     "username": "johndoe",
     "role": "admin",
     "is_active": true
   }
   ```

### Example: User Login Flow

1. **Client sends request:**
   ```
   POST /api/v1/auth/login
   username=johndoe
   password=secret123
   ```

2. **Server validates:**
   - Finds user by username (SQLAlchemy query)
   - Verifies password (Passlib)
   - Checks if user is active

3. **Create JWT token:**
   - Uses Python JOSE to create token
   - Token contains user info (username, role)
   - Token has expiration time

4. **Response:**
   ```json
   {
     "access_token": "eyJ0eXAiOiJKV1QiLCJhbGc...",
     "token_type": "bearer"
   }
   ```

5. **Client uses token:**
   - Stores token
   - Sends token in `Authorization: Bearer <token>` header
   - Server verifies token on each request

### Database Connection Flow

1. **Application starts:**
   - Reads settings from `config.py`
   - Creates database engine (SQLAlchemy)
   - Creates session factory

2. **Request comes in:**
   - FastAPI dependency injection provides database session
   - Router function receives session
   - CRUD operations use session to query database

3. **Request ends:**
   - Database session is closed automatically
   - Connection is returned to pool

---

## Common Patterns

### 1. Router Pattern
```python
from fastapi import APIRouter

router = APIRouter()

@router.post("/signup")
def signup():
    # Handle signup
    pass
```

**Why use it:**
- Organizes endpoints by feature
- Easy to maintain
- Can be included in main app

### 2. Dependency Pattern
```python
def get_current_user(token: str = Depends(oauth2_scheme)):
    # Verify token
    # Return user
    pass
```

**Why use it:**
- Reusable authentication logic
- Applied automatically to endpoints
- Easy to test

### 3. CRUD Pattern
```python
def create_user(db: Session, user: UserCreate):
    # Create user in database
    pass

def get_user_by_username(db: Session, username: str):
    # Get user from database
    pass
```

**Why use it:**
- Separates database logic from API logic
- Reusable database operations
- Easy to test

---

## Learning Resources

### FastAPI
- [FastAPI Official Documentation](https://fastapi.tiangolo.com/)
- [FastAPI Tutorial](https://fastapi.tiangolo.com/tutorial/)

### SQLAlchemy
- [SQLAlchemy Documentation](https://docs.sqlalchemy.org/)
- [SQLAlchemy Tutorial](https://docs.sqlalchemy.org/en/20/tutorial/)

### Python
- [Python Official Documentation](https://docs.python.org/3/)
- [Python Tutorial](https://docs.python.org/3/tutorial/)

### PostgreSQL
- [PostgreSQL Documentation](https://www.postgresql.org/docs/)
- [PostgreSQL Tutorial](https://www.postgresql.org/docs/current/tutorial.html)

---

## Tips for Beginners

1. **Start Small:** Understand one concept at a time
2. **Read the Code:** Go through the project files and understand what each does
3. **Experiment:** Try changing code and see what happens
4. **Use Documentation:** FastAPI's `/docs` endpoint is your friend
5. **Ask Questions:** Don't hesitate to look up concepts you don't understand
6. **Practice:** Build small projects to reinforce learning

---

## Next Steps

1. **Explore the API:** Start the server and visit `http://localhost:8000/docs`
2. **Try the Endpoints:** Use the interactive docs to test the API
3. **Read the Code:** Go through each file and understand what it does
4. **Make Changes:** Try adding a new endpoint or field
5. **Learn More:** Read the official documentation for each tool

---

## Glossary

- **API (Application Programming Interface):** A way for applications to communicate with each other
- **ORM (Object-Relational Mapping):** A technique to interact with databases using objects instead of SQL
- **JWT (JSON Web Token):** A secure way to transmit information between parties
- **Migration:** A script that modifies database structure
- **Schema:** A definition of data structure and validation rules
- **Model:** A Python class that represents a database table
- **Endpoint:** A specific URL that handles a particular type of request
- **Dependency Injection:** A design pattern where dependencies are provided automatically
- **Hash:** A one-way encryption of data (can't be reversed)
- **Session:** A connection to the database for executing queries

---

Happy Learning! 🚀

