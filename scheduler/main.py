"""光因子调度器入口 V2 —— 完整的晶脉哲学工程实现"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from api.routes import accounts, transactions, ecosystem, governance, dashboard
from core.database import engine, Base, AsyncSessionLocal
from photon_core.harmony_engine_v2 import PhotonTuningEngineV2
from photon_core.ledger_sql import SQLPhotonLedger
import networkx as nx
import asyncio

app = FastAPI(
    title="Photon Scheduler",
    version="2.0",
    description="光因子生态调度器 —— 晶脉哲学驱动的合规数据生态治理系统"
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

tuning_engine = PhotonTuningEngineV2(initial_lambdas=(0.4, 0.4, 0.2))
ledger = SQLPhotonLedger(AsyncSessionLocal)
eco_network = nx.Graph()

@app.on_event("startup")
async def startup():
    async with engine.begin() as conn:
        await conn.run_sync(Base.metadata.create_all)
    eco_network.add_node("agent-001", type="agent")
    eco_network.add_node("agent-002", type="agent")
    eco_network.add_node("site-example.com", type="datasource")
    eco_network.add_edge("agent-001", "site-example.com", weight=0.8)
    eco_network.add_edge("agent-002", "site-example.com", weight=-0.3)
    print("[Photon] 调度器启动完成 | 晶脉哲学四重公理已就绪")
    asyncio.create_task(periodic_snapshot())

async def periodic_snapshot():
    while True:
        await asyncio.sleep(60)
        try:
            agents = [n for n, d in eco_network.nodes(data=True) if d.get("type") == "agent"]
            snap = tuning_engine.take_snapshot(eco_network, ledger, agents)
            tuning_engine.auto_tune(snap)
            print(f"[Photon] 快照 H={snap.metrics.H:.3f} | 异常={snap.anomaly_detected}")
        except Exception as e:
            print(f"[Photon] 快照异常: {e}")

app.include_router(accounts.router)
app.include_router(transactions.router)
app.include_router(ecosystem.router)
app.include_router(governance.router)
app.include_router(dashboard.router)

ecosystem.set_engine(tuning_engine)
dashboard.set_engine_and_ledger(tuning_engine, ledger)

@app.get("/")
async def root():
    return {
        "service": "Photon Scheduler",
        "version": "2.0",
        "philosophy": "晶脉哲学四重公理驱动的合规数据生态",
        "axioms": {
            "关系本体论": "光信标定义数据源在生态网络中的位置",
            "矛盾动力论": "A值度量对抗强度，驱动自适应调谐",
            "实践介入论": "每次数据访问都是对生态的一次介入",
            "谐振调谐论": "H值评估生态健康，自动调谐权重λ"
        },
        "endpoints": {
            "health": "/v1/dashboard/health",
            "snapshot": "/v1/dashboard/snapshot/latest",
            "tuning_log": "/v1/dashboard/tuning/log",
            "anomalies": "/v1/dashboard/anomalies",
            "network": "/v1/dashboard/network/topology"
        }
    }
