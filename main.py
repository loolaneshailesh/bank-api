from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import Optional
import sqlite3

app = FastAPI()

def init_db():
    conn = sqlite3.connect("bank.db")
    cursor = conn.cursor()
    cursor.execute("""CREATE TABLE IF NOT EXISTS accounts (
    id INTEGER PRIMARY KEY AUTOINCREMENT,
    account_holder_name TEXT NOT NULL,
    opening_balance REAL NOT NULL)""")
    conn.commit()
    conn.close()

init_db()

class BankAccountCreate(BaseModel):
    account_holder_name : str
    opening_balance : float

@app.post("/accounts")
def create_account(account : BankAccountCreate):
    conn = sqlite3.connect("bank.db")
    cursor = conn.cursor()
    cursor.execute("INSERT INTO accounts (account_holder_name , opening_balance) VALUES (?, ?)",(account.account_holder_name , account.opening_balance))
    conn.commit()
    new_id = cursor.lastrowid
    conn.close()
    return {"message" : "Account created successfully" , "account" : {"id" : new_id , "account_holder_name" : account.account_holder_name , "opening_balance" : account.opening_balance}}

@app.get("/accounts/{account_id}")
def get_account(account_id : int):
    conn = sqlite3.connect("bank.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM accounts WHERE id = ?" , (account_id,))
    account = cursor.fetchone()
    conn.close()
    if account is None:
        raise HTTPException(status_code=404 , detail="Account not found")
    return {"id" : account[0] , "account_holder_name" : account[1] , "opening_balance" : account[2]}

@app.get("/accounts")
def get_all_accounts(min_balance : Optional[float] = None , max_balance : Optional[float] = None):
    conn = sqlite3.connect("bank.db")
    cursor = conn.cursor()
    cursor.execute("SELECT * FROM accounts")
    accounts = cursor.fetchall()
    conn.close()
    result = []
    for account in accounts:
        result.append({"id" : account[0] , "account_holder_name" : account[1] , "opening_balance" : account[2]})
    if min_balance is not None:
        result = [a for a in result if a["opening_balance"] >= min_balance]
    if max_balance is not None:
        result = [a for a in result if a["opening_balance"] <= max_balance]
    return {"total_accounts" : len(result) , "accounts" : result}