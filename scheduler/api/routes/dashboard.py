"""生态仪表盘 API —— 谐振理论可视化"""
from fastapi import APIRouter
from typing import Optional

router = APIRouter(prefix="/v1/dashboard", tags=["dashboard"])

tuning_engine = None
ledger = None

def set_engine_and_ledger(eng, led):
    global tuning_engine, ledger
    tuning_engine = eng
    ledger = led

@router.get("/health")
async def health_report():
    if tuning_engine is None:
        return {"error": "Tuning engine not initialized"}
    return tuning_engine.get_health_report()

@router.get("/snapshot/latest")
async def latest_snapshot():
    if not tuning_engine or not tuning_engine.state_history:
        return {"message": "No snapshots yet"}
    s = tuning_engine.state_history[-1]
    return {
        "timestamp": s.timestamp,
        "U": round(s.metrics.U, 3), "D": round(s.metrics.D, 3),
        "A": round(s.metrics.A, 3), "H": round(s.metrics.H, 3),
        "H_trend": s.H_trend, "H_driven_by": s.H_driven_by,
        "anomaly_detected": s.anomaly_detected,
        "anomaly_detail": s.anomaly_detail if s.anomaly_detected else None,
        "active_agents": s.active_agents, "data_sources": s.data_sources,
        "lambdas": {
            "U": round(tuning_engine.lambda_U, 3),
            "D": round(tuning_engine.lambda_D, 3),
            "A": round(tuning_engine.lambda_A, 3)
        }
    }

@router.get("/snapshot/history")
async def snapshot_history(limit: int = 100):
    if not tuning_engine: return []
    snaps = tuning_engine.state_history[-limit:]
    return [{"timestamp": s.timestamp, "H": round(s.metrics.H, 3),
             "A": round(s.metrics.A, 3), "D": round(s.metrics.D, 3),
             "H_trend": s.H_trend, "anomaly": s.anomaly_detected} for s in snaps]

@router.get("/tuning/log")
async def tuning_log(limit: int = 50):
    if not tuning_engine: return []
    return tuning_engine.tuning_log[-limit:]

@router.get("/anomalies")
async def anomaly_log(limit: int = 20):
    if not tuning_engine: return []
    return tuning_engine.anomaly_log[-limit:]

@router.get("/network/topology")
async def network_topology():
    return {
        "nodes": [
            {"id": "agent-001", "type": "agent", "balance": 95.5},
            {"id": "agent-002", "type": "agent", "balance": 120.0},
            {"id": "site-example.com", "type": "datasource", "trust": 0.85},
        ],
        "edges": [
            {"source": "agent-001", "target": "site-example.com", "weight": 0.8, "type": "compliant"},
            {"source": "agent-002", "target": "site-example.com", "weight": -0.3, "type": "violation"},
        ]
    }
