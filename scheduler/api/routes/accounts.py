from fastapi import APIRouter
from scheduler.dependencies import ledger

router = APIRouter(prefix="/v1/accounts", tags=["accounts"])

@router.get("/{agent_id}/balance")
async def get_balance(agent_id: str):
    return {"agent_id": agent_id, "balance": await ledger.get_balance(agent_id)}

@router.get("/")
async def list_accounts():
    return {"message": "Account list endpoint", "total_accounts": 0}
