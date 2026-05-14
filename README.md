# Order API

Simple FastAPI project with MongoDB.

## What this project does

- Create orders
- Get order details
- Store data in MongoDB Atlas

---

## Technologies Used

- Python
- FastAPI
- MongoDB
- Pymongo

---

## Project Files

```txt
order_api/
│
├── main.py
├── .env
├── requirements.txt
└── README.md
```

---

## Install Packages

```bash
uv pip install -r requirements.txt
```

---

## Run the Project

```bash
uvicorn main:app --reload
```

Open in browser:

```txt
http://127.0.0.1:8000
```

---

## API Documentation

Swagger UI:

```txt
http://127.0.0.1:8000/docs
```

---

## Sample Order Data

```json
{
  "customer_name": "Shudeep",
  "item_name": "Laptop",
  "quantity": 2,
  "total_amount": 120000
}
```

---

## API Routes

### Home Route

```http
GET /
```

### Create Order

```http
POST /orders
```

### Get Order

```http
GET /orders/{id}
```
