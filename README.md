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
- SQLAlchemy (SQLite)

## Quick Start
Run `run.bat` on Windows, or execute:
```bash
pip install -r requirements.txt
uvicorn app.main:app --host 127.0.0.1 --port 8002 --reload
```

## API Endpoints
- `GET /health` - Service health check
- `POST /products` - Add a new product
- `GET /products` - List products (optional `?category=` filter)
- `POST /orders` - Place an order and deduct stock
- `GET /orders/{order_id}` - Retrieve order details and items
- `PATCH /orders/{order_id}/status` - Update order status
