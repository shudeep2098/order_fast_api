from pydantic import BaseModel

class Order(BaseModel):
    customer_name: str
    item_name: str
    quantity: int
    total_amount: float