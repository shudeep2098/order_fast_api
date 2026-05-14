from fastapi import FastAPI, HTTPException
from bson import ObjectId

from models import Order
from database import order_collection

app = FastAPI()


# Home API
@app.get("/")
def home():
    return {
        "message": "Order API Running Successfully"
    }


# POST API
@app.post("/orders")
def create_order(order: Order):

    order_data = {
        "customer_name": order.customer_name,
        "item_name": order.item_name,
        "quantity": order.quantity,
        "total_amount": order.total_amount
    }

    result = order_collection.insert_one(order_data)

    created_order = order_collection.find_one(
        {"_id": result.inserted_id}
    )

    return {
        "success": True,
        "message": "Order created successfully",
        "data": {
            "id": str(created_order["_id"]),
            "customer_name": created_order["customer_name"],
            "item_name": created_order["item_name"],
            "quantity": created_order["quantity"],
            "total_amount": created_order["total_amount"]
        }
    }


# GET API
@app.get("/orders/{order_id}")
def get_order(order_id: str):

    if not ObjectId.is_valid(order_id):
        raise HTTPException(
            status_code=400,
            detail="Invalid Order ID"
        )

    order = order_collection.find_one(
        {"_id": ObjectId(order_id)}
    )

    if not order:
        raise HTTPException(
            status_code=404,
            detail="Order Not Found"
        )

    return {
        "success": True,
        "data": {
            "id": str(order["_id"]),
            "customer_name": order["customer_name"],
            "item_name": order["item_name"],
            "quantity": order["quantity"],
            "total_amount": order["total_amount"]
        }
    }