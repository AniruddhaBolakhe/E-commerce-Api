# E-Commerce Backend API

A RESTful backend API for an e-commerce platform built with **FastAPI** and **SQLite**. Covers core e-commerce functionality: user authentication, product catalog, shopping cart, and order management.

## Tech Stack

| Layer | Technology |
|-------|-----------|
| Framework | FastAPI 0.135+ |
| Server | Uvicorn |
| Database | SQLite (via raw SQL + `sqlite3`) |
| Validation | Pydantic v2 |
| Package Manager | [uv](https://github.com/astral-sh/uv) |
| Container | Docker |

## Project Structure

```
app/
├── main.py          # FastAPI app entry point, route registration
├── database.py      # SQLite connection setup
├── models.py        # Table definitions (CREATE TABLE statements)
├── schemas.py       # Pydantic request/response models
├── crud.py          # Reusable DB query functions
├── auth.py          # /register and /login routes
├── product.py       # Product CRUD routes
├── category.py      # Category routes
├── cart.py          # Cart management routes
├── order.py         # Order placement and history routes
└── test_api.py      # Test suite
```

## Getting Started

### Prerequisites

- Python 3.12+
- [uv](https://github.com/astral-sh/uv) (or pip)

### Installation

```bash
# Clone the repository
git clone <repo-url>
cd E-Commerce_Backend_Api/app

# Install dependencies with uv
uv sync

# Or with pip
pip install fastapi uvicorn pydantic[email]
```

### Run the Server

```bash
uvicorn main:app --reload
```

The API will be available at `http://127.0.0.1:8000`.

Interactive docs: `http://127.0.0.1:8000/docs`

### Run with Docker

```bash
docker build -t ecommerce-api .
docker run -p 8000:8000 ecommerce-api
```

### Run Tests

```bash
pytest test_api.py
```

## API Endpoints

### Auth

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/register` | Register a new user |
| POST | `/login` | Login and receive a token |

### Products

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/products` | Create a product |
| GET | `/products` | List all products |
| GET | `/products/{id}` | Get a product by ID |
| PUT | `/products/{id}` | Update a product |
| DELETE | `/products/{id}` | Delete a product |

### Categories

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/categories` | Create a category |
| GET | `/categories` | List all categories |

### Cart

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/cart/add` | Add item to cart |
| DELETE | `/cart/remove/{id}` | Remove item from cart |

### Orders

| Method | Endpoint | Description |
|--------|----------|-------------|
| POST | `/orders?user_id={id}` | Place an order from cart |
| GET | `/orders/{user_id}` | Get order history for a user |

## Data Models

### User
```
id, username (unique), email (unique), password
```

### Category
```
id, name (unique)
```

### Product
```
id, name, description, price, stock, category_id → categories
```

### Cart / Cart Items
```
Cart:      id, user_id → users
CartItem:  id, cart_id → carts, product_id → products, quantity
```

### Order / Order Items
```
Order:     id, user_id → users, total, created_at
OrderItem: id, order_id → orders, product_id → products, quantity, price
```

## Key Behaviors

- **Order placement** validates stock availability for all items before deducting any, ensuring atomicity. Stock is reduced and the cart is cleared on success.
- **Cart** is created automatically on a user's first `cart/add` request.
- **Parameterized queries** are used throughout to prevent SQL injection.

## Notes

- Authentication uses a simple token scheme (`simple-token-{username}`). Not suitable for production — replace with JWT and hashed passwords before deploying.
- SQLite is used for simplicity; swap `database.py` to use PostgreSQL/MySQL for production workloads.
