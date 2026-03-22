# FastAPI Starter Template

Starter template untuk proyek FastAPI dengan autentikasi JWT, SQLAlchemy ORM, dan Alembic migrations.

## Features

- ✅ FastAPI framework
- ✅ JWT Authentication (register, login)
- ✅ SQLAlchemy 2.0 ORM
- ✅ Alembic database migrations
- ✅ PostgreSQL database
- ✅ Modular architecture
- ✅ Password hashing dengan bcrypt
- ✅ CORS middleware
- ✅ Pydantic settings management

## Project Structure

```
app/
├── core/
│   ├── config.py          # Environment configuration
│   ├── database.py        # Database connection
│   └── base.py           # SQLAlchemy base model
├── modules/
│   ├── auth/             # Authentication endpoints
│   │   ├── router.py
│   │   ├── services.py
│   │   ├── schemas.py
│   │   └── dependencies.py
│   └── users/            # User management
│       ├── router.py
│       ├── services.py
│       ├── schemas.py
│       └── models.py
├── shared/
│   └── utils/
│       └── password.py   # Password utilities
└── main.py              # Application entry point
```

## Requirements

- Python 3.12+
- PostgreSQL

## Installation

1. Clone repository:
```bash
git clone <repository-url>
cd starter
```

2. Create virtual environment:
```bash
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
# atau
.venv\Scripts\activate     # Windows
```

3. Install dependencies:
```bash
pip install -r requirements.txt
```

4. Setup environment variables:
```bash
cp .env.example .env
```

Edit `.env` dan isi dengan konfigurasi Anda:
```env
APP_NAME=Your App Name
APP_PREFIX=/api/v1

DATABASE_HOSTNAME=localhost
DATABASE_PORT=5432
DATABASE_PASSWORD=your_password
DATABASE_NAME=your_database
DATABASE_USERNAME=postgres

SECRET_KEY=your-secret-key-here
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=60

BACKEND_CORS_ORIGINS=["http://localhost:3000"]
```

5. Create database:
```bash
createdb your_database
# atau via psql
psql -U postgres -c "CREATE DATABASE your_database;"
```

6. Run migrations:
```bash
# Generate initial migration
alembic revision --autogenerate -m "Initial migration"

# Apply migration
alembic upgrade head
```

7. Run server:
```bash
uvicorn app.main:app --reload
```

Server akan berjalan di http://127.0.0.1:8000

## API Documentation

Setelah server berjalan, akses:
- Swagger UI: http://127.0.0.1:8000/docs
- ReDoc: http://127.0.0.1:8000/redoc

## Available Endpoints

### Authentication
- `POST /api/v1/auth/register` - Register user baru
- `POST /api/v1/auth/login` - Login dan dapatkan access token

### Users
- `GET /api/v1/users/me` - Get current user (requires authentication)

## Usage Example

### Register
```bash
curl -X POST "http://127.0.0.1:8000/api/v1/auth/register" \
  -H "Content-Type: application/json" \
  -d '{
    "username": "john",
    "email": "john@example.com",
    "password": "password123"
  }'
```

### Login
```bash
curl -X POST "http://127.0.0.1:8000/api/v1/auth/login" \
  -H "Content-Type: application/x-www-form-urlencoded" \
  -d "username=john@example.com&password=password123"
```

### Get Current User
```bash
curl -X GET "http://127.0.0.1:8000/api/v1/users/me" \
  -H "Authorization: Bearer <your-access-token>"
```

## Adding New Modules

1. Create module directory:
```bash
mkdir -p app/modules/your_module
```

2. Create files:
```
app/modules/your_module/
├── __init__.py
├── models.py      # SQLAlchemy models
├── schemas.py     # Pydantic schemas
├── services.py    # Business logic
└── router.py      # API endpoints
```

3. Register router di `app/main.py`:
```python
from app.modules.your_module.router import router as your_module_router

app.include_router(your_module_router, prefix=settings.app_prefix)
```

4. Generate migration:
```bash
alembic revision --autogenerate -m "Add your_module table"
alembic upgrade head
```

## Development

### Create new migration:
```bash
alembic revision --autogenerate -m "description"
```

### Apply migrations:
```bash
alembic upgrade head
```

### Rollback migration:
```bash
alembic downgrade -1
```

### Check migration history:
```bash
alembic history
```

## License

MIT
