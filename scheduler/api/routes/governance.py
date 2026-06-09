from fastapi import APIRouter

router = APIRouter(prefix="/v1/governance", tags=["governance"])

@router.post("/vote/weight")
async def vote_weight(proposal: dict):
    return {"status": "recorded", "proposal": proposal}

@router.get("/proposals")
async def list_proposals():
    return {"proposals": [], "active_voting_period": False}

@router.post("/proposals")
async def create_proposal(proposal: dict):
    return {"status": "created", "proposal_id": "prop_001", "proposal": proposal}
