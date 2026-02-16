# Logistics Inventory & Order Management Service

Production-ready Inventory & Order Management API built using:

- FastAPI
- PostgreSQL
- SQLAlchemy
- Alembic
- Docker

This service manages Products and Orders with transactional stock handling and concurrency safety.

---

# Prerequisites

Ensure the following are installed:

- Python 3.10+
- PostgreSQL (if running locally without Docker)
- Docker
- Docker Compose

---

# Running the Application (Traditional Setup)

## 1. Clone the Repository

```bash
git clone https://github.com/abdulghaffarnba/inventory-order-mgt-services.git
cd inventory-order-mgt-services
```

## 2. Create Virtual Environment (Recommended)

```bash
python -m venv venv
```

### Activate the Environment

macOS / Linux:

```bash
source venv/bin/activate
```

Windows:

```bash
venv\Scripts\activate
```

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

## 4. Create Environment File

Create a `.env` file in the root directory.

```env
ENVIRONMENT=local
LOG_LEVEL=INFO

PSQL_HOST_SERVER=localhost
PSQL_USER=postgres
PSQL_PASSWORD=postgres
PSQL_DATABASE=logistics
PSQL_PORT=5432
```

Ensure the PostgreSQL database `logistics` exists if running locally.

## 5. Run Database Migrations

```bash
alembic upgrade head
```

## 6. Start the Application

```bash
uvicorn application:application --reload --port 8000
```

## 7. Verify Application

```bash
curl http://localhost:8000/health
```

Expected response:

```json
{
  "message":"local API is working!"
}
```

---

# Running with Docker (Recommended)

Docker setup will:

- Start PostgreSQL
- Create the database
- Run Alembic migrations
- Start the API

## 1. Build and Start Containers

```bash
docker compose up --build
```

## 2. Access the Application

Base URL:

```
http://localhost:8000
```

Health check:

```bash
curl http://localhost:8000/health
```

## 3. Stop Containers

```bash
docker compose down
```

To reset the database:

```bash
docker compose down -v
```

---

# Running Tests

```bash
pytest
```

---

# API Documentation

Swagger UI:

```
http://localhost:8000/docs
```

ReDoc:

```
http://localhost:8000/redoc
```

OpenAPI JSON:

```
http://localhost:8000/openapi.json
```

---

# Production Run (Gunicorn)

```bash
gunicorn -k uvicorn.workers.UvicornWorker application:application
```

Recommended for production:

- Managed PostgreSQL
- Secure secret management
- Container orchestration (ECS/Kubernetes)
- Auth

---

# Health Endpoint

```
GET /health
```

Used for monitoring and readiness checks.

---
