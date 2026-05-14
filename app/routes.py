from fastapi import APIRouter, HTTPException
from app.models import BankAccountCreate
import sqlite3
router = APIRouter()
@router.post("/accounts")
def create_account(account: BankAccountCreate):
    conn = sqlite3.connect("bank.db")
    cursor = conn.cursor()
    linked_services_str = ", ".join(account.linked_services)
    cursor.execute("INSERT INTO accounts (account_holder_name, account_type, opening_balance, active_status, linked_services) VALUES (?, ?, ?, ?, ?)",
    (account.account_holder_name, account.account_type, account.opening_balance, int(account.active_status), linked_services_str))

    conn.commit()
    new_id = cursor.lastrowid
    conn.close()
    return {
        "message": "Account created successfully",
        "account": {
            "id": new_id,
            "account_holder_name": account.account_holder_name,
            "account_type": account.account_type,
            "opening_balance": account.opening_balance,
            "active_status": account.active_status,
            "linked_services": account.linked_services
        }
    }
@router.get("/accounts/{account_id}")
def get_account(account_id: int):
    conn = sqlite3.connect("bank.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM accounts WHERE id = ?", (account_id,))
    account = cursor.fetchone()
    conn.close()
    if account is None:
        raise HTTPException(status_code=404, detail="Account not found")
    if account[3] >= 1000:
        balance_status = "Sufficient balance"
    else:
        balance_status = "Low balance"
    linked_services_list = account[5].split(", ")
    total_linked_services = len(linked_services_list)
    return {
        "account_holder_name": account[1],
        "account_type": account[2],
        "opening_balance": account[3],
        "active_status": bool(account[4]),
        "total_linked_services": total_linked_services,
        "balance_status": balance_status
    }
@router.get("/accounts")
def get_all_accounts(account_type: str = None):
    conn = sqlite3.connect("bank.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM accounts")
    accounts = cursor.fetchall()
    conn.close()
    result = []
    for account in accounts:
        result.append({
            "id": account[0],
            "account_holder_name": account[1],
            "account_type": account[2],
            "opening_balance": account[3],
            "active_status": bool(account[4]),
            "linked_services": account[5].split(", ")
        })
    if account_type is not None:
        result = [a for a in result if a["account_type"].lower() == account_type.lower()]
    return {
        "total_accounts": len(result),
        "accounts": result
    }