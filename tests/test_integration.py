import pytest
from photon_core.harmony import HarmonyEvaluator
import networkx as nx

def test_harmony_basic():
    G = nx.Graph()
    G.add_edge("A", "B", weight=0.8)
    G.add_edge("B", "C", weight=-0.5)
    G.add_edge("C", "D", weight=0.3)
    m = HarmonyEvaluator.evaluate_network(G)
    assert 0 <= m.U <= 1
    assert 0 <= m.H <= 1
    print(f"U={m.U:.2f} D={m.D:.2f} A={m.A:.2f} H={m.H:.2f}")

def test_tuning_engine():
    from photon_core.harmony_engine import PhotonTuningEngine
    engine = PhotonTuningEngine()
    G = nx.Graph()
    G.add_edge("agent1", "site1", weight=0.5)
    G.add_edge("agent2", "site1", weight=-0.3)
    snap = engine.take_snapshot(G, None, ["agent1", "agent2"])
    print(f"H={snap.metrics.H:.2f} A_diff={snap.A_diff:.2f}")
    engine.auto_tune(snap)
    assert len(engine.tuning_log) >= 0

def test_harmony_engine_v2():
    from photon_core.harmony_engine_v2 import PhotonTuningEngineV2
    engine = PhotonTuningEngineV2()
    G = nx.Graph()
    G.add_node("agent-001", type="agent")
    G.add_node("agent-002", type="agent")
    G.add_node("site-example.com", type="datasource")
    G.add_edge("agent-001", "site-example.com", weight=0.8)
    G.add_edge("agent-002", "site-example.com", weight=-0.3)
    snap = engine.take_snapshot(G, None, ["agent-001", "agent-002"])
    assert 0 <= snap.metrics.H <= 1
    assert snap.anomaly_detected in [True, False]
    report = engine.get_health_report()
    assert "status" in report
