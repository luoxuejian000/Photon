from fastapi import APIRouter
from photon_core.beacon import AccessRequest, AccessGrant
from scheduler.dependencies import ledger

router = APIRouter(prefix="/v1/access", tags=["access"])

@router.post("/request")
async def request_access(req: AccessRequest):
    balance = await ledger.get_balance(req.agent_id)
    cost = 1
    if balance < cost:
        return AccessGrant(allowed=False, reason="Insufficient balance", cost_photon=cost).dict()
    audit_id = await ledger.debit(req.agent_id, cost, req.request_id)
    return AccessGrant(
        allowed=True, reason="Granted",
        compliance_headers={"X-Photon-Agent": req.agent_id, "X-Photon-Audit": audit_id},
        cost_photon=cost, audit_id=audit_id
    ).dict()
