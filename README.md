# E-commerce API

A clean, transactional E-commerce REST API built with FastAPI and SQLAlchemy, featuring product catalog management, stock validation, and order lifecycle tracking.

## Features
- Product catalog creation and category filtering
- Transactional order placement with stock validation and automatic inventory deduction
- Order status lifecycle (`pending`, `paid`, `shipped`, `delivered`, `cancelled`)
- Interactive OpenAPI / Swagger documentation at `/docs`

## Tech Stack
- Python 3.12+
- FastAPI & Uvicorn
- SQLAlchemy (SQLite) & Pytest

## Configuration
Copy `.env.example` to `.env`:
```bash
cp .env.example .env
```

## Quick Start

### Docker
```bash
docker compose up --build
```

### Local (Windows / Linux)
Run `run.bat` on Windows, or execute:
```bash
pip install -r requirements.txt
uvicorn app.main:app --host 127.0.0.1 --port 8002 --reload
```

## Running Tests
```bash
pytest -v
```

## API Examples (cURL)

Create Product:
```bash
curl -X POST http://127.0.0.1:8002/products \
  -H "Content-Type: application/json" \
  -d '{"name":"Laptop","category":"electronics","price":1200,"stock":10}'
```

Place Order:
```bash
curl -X POST http://127.0.0.1:8002/orders \
  -H "Content-Type: application/json" \
  -d '{"customer_email":"buyer@example.com","items":[{"product_id":1,"quantity":2}]}'
```
