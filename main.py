from fastapi import FastAPI, HTTPException, Query
from bson import ObjectId

from models import Order
from database import order_collection

app = FastAPI()


@app.get("/")
def home():
    return {
        "message": "Order API Running Successfully"
    }


@app.post("/orders")
def create_order(order: Order):

    order_data = {
        "customer_name": order.customer_name,
        "items": order.items,
        "quantity": order.quantity,
        "total_amount": order.total_amount,
        "payment_status": order.payment_status
    }

    result = order_collection.insert_one(order_data)

    return {
        "success": True,
        "message": "Order created successfully",

        # inserted order id
        "order_id": str(result.inserted_id),

        # order details
        "data": {
            "customer_name": order.customer_name,
            "items": order.items,
            "total_items": len(order.items),
            "quantity": order.quantity,
            "total_amount": order.total_amount,
            "payment_status": order.payment_status
        }
    }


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
            "customer_name": order["customer_name"],
            "total_items": len(order["items"]),
            "quantity": order["quantity"],
            "total_amount": order["total_amount"],
            "payment_status": order["payment_status"]
        }
    }


@app.get("/orders")
def filter_orders(
    payment_status: str = Query(...)
):

    payment_status = payment_status.lower()

    if payment_status not in ["paid", "unpaid"]:
        raise HTTPException(
            status_code=400,
            detail="Payment status must be Paid or Unpaid"
        )

    orders = order_collection.find(
        {"payment_status": payment_status}
    )

    filtered_orders = []

    for order in orders:

        filtered_orders.append({

            "id": str(order["_id"]),

            "customer_name": order["customer_name"],

            "total_items": len(order["items"]),

            "quantity": order["quantity"],

            "total_amount": order["total_amount"],

            "payment_status": order["payment_status"]
        })

    return {
        "success": True,
        "total_orders": len(filtered_orders),
        "orders": filtered_orders
    }