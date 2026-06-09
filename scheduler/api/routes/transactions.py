"""交易记录 API"""
from fastapi import APIRouter
from typing import List

router = APIRouter(prefix="/v1/transactions", tags=["transactions"])

@router.get("/")
async def list_transactions(limit: int = 50):
    return {"transactions": [], "message": "Transaction list endpoint"}

@router.get("/{txn_id}")
async def get_transaction(txn_id: str):
    return {"txn_id": txn_id, "message": "Transaction detail endpoint"}
