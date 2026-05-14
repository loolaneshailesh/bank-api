from pydantic import BaseModel
from typing import List

class BankAccountCreate(BaseModel):
    account_holder_name: str
    account_type: str
    opening_balance: float
    active_status: bool
    linked_services: List[str]