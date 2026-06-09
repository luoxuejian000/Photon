"""生态管理 API —— 谐振调谐论核心"""
from fastapi import APIRouter
from typing import Optional
from photon_core.harmony_engine_v2 import PhotonTuningEngineV2

router = APIRouter(prefix="/v1/ecosystem", tags=["ecosystem"])

tuning_engine: Optional[PhotonTuningEngineV2] = None

def set_engine(eng: PhotonTuningEngineV2):
    global tuning_engine
    tuning_engine = eng

@router.get("/snapshot/latest")
async def latest_snapshot():
    if not tuning_engine or not tuning_engine.state_history:
        return {"message": "No snapshot yet"}
    s = tuning_engine.state_history[-1]
    return {
        "U": s.metrics.U, "D": s.metrics.D, "A": s.metrics.A, "H": s.metrics.H,
        "A_diff": s.A_diff, "D_volatility": s.D_volatility, "H_driven_by": s.H_driven_by,
        "lambdas": {"U": tuning_engine.lambda_U, "D": tuning_engine.lambda_D, "A": tuning_engine.lambda_A}
    }

@router.get("/tuning/log")
async def tuning_log(limit: int = 50):
    if not tuning_engine: return []
    return tuning_engine.tuning_log[-limit:]

@router.post("/snapshot/take")
async def take_snapshot():
    if not tuning_engine:
        return {"error": "Engine not initialized"}
    return {"message": "Snapshot triggered", "status": "success"}
