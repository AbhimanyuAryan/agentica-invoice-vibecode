from dataclasses import dataclass
from typing import Optional

@dataclass
class Transaction:
    item_name: str
    quantity: int
    unit_price: float
    unit_discount: Optional[float]
    total_price: float

@dataclass
class ReceiptData:
    transactions: list[Transaction]
    subtotal: Optional[float]
    service_charge: Optional[float]
    tax: Optional[float]
    rounding: Optional[float]
    discount_on_total: Optional[float]
    grand_total: float
