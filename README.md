# FastAPI CRUD Project

A sample FastAPI project with authentication, user management, and role-based access control (admin and super_admin).

## Features

- FastAPI framework with Python 3.11.7
- SQLAlchemy ORM for database operations
- Alembic for database migrations
- PostgreSQL database
- JWT-based authentication
- User signup and login
- Role-based access control (admin and super_admin)
- Password hashing with bcrypt

## Project Structure

```
fast-api-crud/
├── app/
│   ├── __init__.py
│   ├── main.py              # FastAPI application entry point
│   ├── database.py          # Database configuration
│   ├── core/
│   │   ├── __init__.py
│   │   ├── config.py        # Application settings
│   │   └── security.py      # Security utilities (JWT, password hashing)
│   ├── models/
│   │   ├── __init__.py
│   │   └── user.py          # User model
│   ├── schemas/
│   │   ├── __init__.py
│   │   └── user.py          # Pydantic schemas for validation
│   ├── crud/
│   │   ├── __init__.py
│   │   └── user.py          # Database operations
│   └── routers/
│       ├── __init__.py
│       └── auth.py          # Authentication routes
├── alembic/                 # Alembic migrations
│   ├── env.py
│   ├── script.py.mako
│   └── versions/            # Migration files
├── alembic.ini              # Alembic configuration
├── requirements.txt         # Python dependencies
└── README.md               # This file
```

## Prerequisites

- Python 3.11.7
- PostgreSQL (running locally)
- Database named `fast_db` created in PostgreSQL
- pip (Python package manager)

## Setup Instructions

### 1. Create Virtual Environment

```bash
python3.11 -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
```

### 2. Install Dependencies

```bash
pip install -r requirements.txt
```

### 3. Database Setup

Ensure PostgreSQL is running and create the database:

```bash
# Connect to PostgreSQL
psql -U postgres

# Create database
CREATE DATABASE fast_db;

# Exit psql
\q
```

### 4. Configure Database Connection

Create a `.env` file in the project root to configure your database connection. You have two options:

**Option 1: Use full DATABASE_URL**
```bash
# Create .env file
cat > .env << EOF
DATABASE_URL=postgresql://postgres:admin@localhost:5432/fast_db
SECRET_KEY=your-secret-key-change-this-in-production
EOF
```

**Option 2: Use individual components (recommended)**
```bash
# Create .env file
cat > .env << EOF
DB_USER=postgres
DB_PASSWORD=admin
DB_HOST=localhost
DB_PORT=5432
DB_NAME=fast_db
SECRET_KEY=your-secret-key-change-this-in-production
EOF
```

**Note:** 
- Default password is set to `admin` in the configuration
- If your PostgreSQL uses a different password, update `DB_PASSWORD` in `.env` file
- If your PostgreSQL uses trust authentication (no password), set `DB_PASSWORD=` (empty)
- If you're using a different PostgreSQL user, update `DB_USER` accordingly

**Default values (if .env file is not created):**
- `DB_USER=postgres`
- `DB_PASSWORD=admin`
- `DB_HOST=localhost`
- `DB_PORT=5432`
- `DB_NAME=fast_db`

### 5. Test Database Connection (Optional)

Before running migrations, you can test your database connection:

```bash
python test_db_connection.py
```

This will verify that your database credentials are correct and the database exists.

### 6. Run Database Migrations

```bash
# Create initial migration
alembic revision --autogenerate -m "Initial migration"

# Apply migrations
alembic upgrade head
```

**Note:** If you get a connection error, make sure:
1. PostgreSQL is running: `pg_isready` or `brew services list` (on macOS)
2. Your `.env` file has the correct credentials
3. The database `fast_db` exists (create it with `CREATE DATABASE fast_db;`)

### 7. Run the Application

```bash
uvicorn app.main:app --reload
```

The API will be available at:
- API: http://localhost:8000
- API Documentation: http://localhost:8000/docs
- Alternative API Documentation: http://localhost:8000/redoc

## API Endpoints

### Authentication

#### Signup
- **POST** `/api/v1/auth/signup`
- **Body:**
  ```json
  {
    "email": "user@example.com",
    "username": "username",
    "password": "password123",
    "full_name": "Full Name",
    "role": "admin"  # or "super_admin"
  }
  ```

#### Login
- **POST** `/api/v1/auth/login`
- **Body (form-data):**
  - `username`: username
  - `password`: password
- **Response:**
  ```json
  {
    "access_token": "eyJ0eXAiOiJKV1QiLCJhbGc...",
    "token_type": "bearer"
  }
  ```

#### Get Current User
- **GET** `/api/v1/auth/me`
- **Headers:**
  - `Authorization: Bearer <access_token>`

### Other Endpoints

- **GET** `/` - Root endpoint
- **GET** `/health` - Health check

## User Roles

- **admin**: Standard administrator role
- **super_admin**: Super administrator role with elevated privileges

## Usage Example

### 1. Signup

```bash
curl -X POST "http://localhost:8000/api/v1/auth/signup" \
  -H "Content-Type: application/json" \
  -d '{
    "email": "admin@example.com",
    "username": "admin",
    "password": "admin123",
    "full_name": "Admin User",
    "role": "admin"
  }'
```

### 2. Login

```bash
curl -X POST "http://localhost:8000/api/v1/auth/login" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=admin&password=admin123"
```

### 3. Get Current User

```bash
curl -X GET "http://localhost:8000/api/v1/auth/me" \
  -H "Authorization: Bearer <your_access_token>"
```

## Development

### Running Tests

(Add test instructions when tests are added)

### Creating New Migrations

```bash
# After modifying models
alembic revision --autogenerate -m "Description of changes"
alembic upgrade head
```

### Rollback Migration

```bash
alembic downgrade -1  # Rollback one migration
```

## Environment Variables

You can set the following environment variables or create a `.env` file:

### Database Configuration

**Option 1: Use DATABASE_URL**
- `DATABASE_URL`: Full PostgreSQL connection string (e.g., `postgresql://user:password@host:port/dbname`)

**Option 2: Use individual components** (recommended)
- `DB_USER`: PostgreSQL username (default: `postgres`)
- `DB_PASSWORD`: PostgreSQL password (default: `admin`)
- `DB_HOST`: PostgreSQL host (default: `localhost`)
- `DB_PORT`: PostgreSQL port (default: `5432`)
- `DB_NAME`: Database name (default: `fast_db`)

### Security
- `SECRET_KEY`: Secret key for JWT token signing (required in production)
- `ACCESS_TOKEN_EXPIRE_MINUTES`: Token expiration time in minutes (default: 30)

### CORS
- `BACKEND_CORS_ORIGINS`: Comma-separated list of allowed origins (default: `["*"]`)

## Troubleshooting

### Database Connection Issues

If you encounter password authentication errors:

1. **Check your PostgreSQL credentials:**
   ```bash
   # Test connection with psql
   psql -U postgres -h localhost -d postgres
   ```

2. **Verify your .env file:**
   - Make sure `DB_USER` matches your PostgreSQL username
   - If you have a password, set `DB_PASSWORD` in `.env`
   - If using trust authentication (no password), leave `DB_PASSWORD` empty

3. **Check if PostgreSQL is running:**
   ```bash
   # On macOS with Homebrew
   brew services list | grep postgresql
   
   # Or check if it's listening on port 5432
   lsof -i :5432
   ```

4. **Verify database exists:**
   ```bash
   psql -U postgres -h localhost -c "\l" | grep fast_db
   ```

5. **Test connection with the test script:**
   ```bash
   python test_db_connection.py
   ```

## Security Notes

- Change the `SECRET_KEY` in production
- Use environment variables for sensitive data
- Keep your database credentials secure
- Use HTTPS in production

## License

This project is a sample/educational project.

