"""完整演示脚本 —— 展示晶脉哲学四重公理如何运转"""
import asyncio
import networkx as nx
from photon_core.harmony import HarmonyEvaluator
from photon_core.harmony_engine_v2 import PhotonTuningEngineV2

async def demo():
    print("=" * 60)
    print("  Photon 光因子生态 —— 晶脉哲学四重公理演示")
    print("=" * 60)

    print("\n[关系本体论] 构建数据生态关系网络...")
    G = nx.Graph()
    for i in range(1, 4):
        G.add_node(f"agent-{i:03d}", type="agent", balance=100.0)
    for i, url in enumerate(["site-a.com", "site-b.org", "site-c.io"]):
        G.add_node(url, type="datasource", trust=0.5 + i * 0.15)
    G.add_edge("agent-001", "site-a.com", weight=0.9, relation="compliant_research")
    G.add_edge("agent-001", "site-b.org", weight=0.7, relation="compliant_commercial")
    G.add_edge("agent-002", "site-b.org", weight=0.8, relation="compliant_research")
    G.add_edge("agent-003", "site-c.io", weight=-0.6, relation="scraping_violation")
    print(f"  节点数: {G.number_of_nodes()} | 边数: {G.number_of_edges()}")

    print("\n[谐振调谐论] 初次和谐度评估...")
    metrics = HarmonyEvaluator.evaluate_network(G)
    print(f"  U={metrics.U:.3f} D={metrics.D:.3f} A={metrics.A:.3f} H={metrics.H:.3f}")

    print("\n[矛盾动力论] 动态调谐引擎运行...")
    engine = PhotonTuningEngineV2()
    for i in range(5):
        if i == 2:
            G.add_edge("agent-002", "site-c.io", weight=-0.5, relation="new_violation")
            print(f"  第{i+1}轮: 新增违规边 → 对抗性上升")
        elif i == 4:
            if G.has_edge("agent-003", "site-c.io"):
                G.remove_edge("agent-003", "site-c.io")
            G.add_edge("agent-003", "site-a.com", weight=0.4, relation="repaired")
            print(f"  第{i+1}轮: 违规修复 + 新增合规边 → 生态自我修复")
        else:
            print(f"  第{i+1}轮: 生态稳定运行")
        snap = engine.take_snapshot(G, None, ["agent-001", "agent-002", "agent-003"])
        engine.auto_tune(snap)
        print(f"    H={snap.metrics.H:.3f} A={snap.metrics.A:.3f} λ=({engine.lambda_U:.2f},{engine.lambda_D:.2f},{engine.lambda_A:.2f}) 趋势={snap.H_trend} 异常={snap.anomaly_detected}")

    print("\n[实践介入论] 调谐日志...")
    for log in engine.tuning_log:
        print(f"  [{log['reason']}] H={log['H']:.3f} λ=({log['lambdas']['lambda_U']:.2f},{log['lambdas']['lambda_D']:.2f},{log['lambdas']['lambda_A']:.2f})")

    print("\n[谐振调谐论] 生态健康报告...")
    report = engine.get_health_report()
    for k, v in report.items():
        print(f"  {k}: {v}")
    print("\n" + "=" * 60)
    print("  演示完成。")
    print("=" * 60)

if __name__ == "__main__":
    asyncio.run(demo())
