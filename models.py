from pydantic import BaseModel

class Order(BaseModel):
    customer_name: str
    items: list[str]
    quantity: int
    total_amount: float
    payment_status: str