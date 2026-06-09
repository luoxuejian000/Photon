"""动态调谐引擎 V2 —— 完整的谐振调谐论工程实现"""
import time, json, asyncio
import numpy as np
import networkx as nx
from typing import List, Dict, Optional, Tuple
from dataclasses import dataclass, field
from .harmony import HarmonyEvaluator
from .beacon import HarmonyMetrics

@dataclass
class PhotonStateSnapshot:
    timestamp: float
    metrics: HarmonyMetrics
    active_agents: int
    data_sources: int
    total_photon_minted: float = 0.0
    avg_photon_balance: float = 0.0
    A_diff: float = 0.0
    D_volatility: float = 0.0
    H_trend: str = "stable"
    H_driven_by: str = "balanced"
    anomaly_detected: bool = False
    anomaly_detail: str = ""

class PhotonTuningEngineV2:
    def __init__(self, initial_lambdas: Tuple[float, float, float] = (0.4, 0.4, 0.2)):
        self.lambda_U, self.lambda_D, self.lambda_A = initial_lambdas
        self.state_history: List[PhotonStateSnapshot] = []
        self.tuning_log: List[Dict] = []
        self.anomaly_log: List[Dict] = []
        self._anomaly_threshold_A = 0.3
        self._anomaly_threshold_D_vol = 0.2
        self._smoothing_window = 5

    def take_snapshot(self, G: nx.Graph, ledger, agents: List[str]) -> PhotonStateSnapshot:
        metrics = HarmonyEvaluator.evaluate_network(
            G, lambda_U=self.lambda_U, lambda_D=self.lambda_D, lambda_A=self.lambda_A
        )
        A_diff, D_vol, H_trend, H_driven = 0.0, 0.0, "stable", "balanced"
        if self.state_history:
            last = self.state_history[-1]
            A_diff = metrics.A - last.metrics.A
            recent_D = [s.metrics.D for s in self.state_history[-10:]]
            D_vol = float(np.std(recent_D)) if len(recent_D) >= 2 else 0.0
            recent_H = [s.metrics.H for s in self.state_history[-self._smoothing_window:]]
            recent_H.append(metrics.H)
            if len(recent_H) >= 3:
                H_slope = np.polyfit(range(len(recent_H)), recent_H, 1)[0]
                if H_slope > 0.02: H_trend = "rising"
                elif H_slope < -0.02: H_trend = "falling"
            dU = self.lambda_U * (metrics.U - last.metrics.U)
            dD = self.lambda_D * (metrics.D - last.metrics.D)
            dA = -self.lambda_A * (metrics.A - last.metrics.A)
            best = max(abs(dU), abs(dD), abs(dA))
            if best == abs(dU): H_driven = "U"
            elif best == abs(dD): H_driven = "D"
            else: H_driven = "A"
        anomaly_detected = False
        anomaly_detail = ""
        if metrics.A > self._anomaly_threshold_A:
            anomaly_detected = True
            anomaly_detail = f"对抗性A值过高({metrics.A:.2f})，生态可能面临信任危机"
        if D_vol > self._anomaly_threshold_D_vol:
            anomaly_detected = True
            anomaly_detail += f" | 发展性D值剧烈波动({D_vol:.2f})，生态不稳定"
        if H_trend == "falling" and len(self.state_history) >= 3:
            anomaly_detected = True
            anomaly_detail += f" | H值持续下降趋势，需人工介入"
        snap = PhotonStateSnapshot(
            timestamp=time.time(), metrics=metrics,
            active_agents=len(agents),
            data_sources=G.number_of_nodes() - len(agents),
            A_diff=A_diff, D_volatility=D_vol,
            H_trend=H_trend, H_driven_by=H_driven,
            anomaly_detected=anomaly_detected, anomaly_detail=anomaly_detail.strip()
        )
        self.state_history.append(snap)
        if anomaly_detected:
            self.anomaly_log.append({
                "timestamp": time.time(),
                "A": metrics.A, "H": metrics.H,
                "detail": anomaly_detail.strip()
            })
        return snap

    def auto_tune(self, snapshot: PhotonStateSnapshot):
        tuned = False
        if snapshot.A_diff > 0.1:
            self.lambda_A = min(0.6, self.lambda_A + 0.05)
            self.lambda_U = max(0.2, self.lambda_U - 0.03)
            self.lambda_D = max(0.2, self.lambda_D - 0.02)
            tuned = True
            self._log("A值攀升，提高λ_A压制对抗", snapshot)
        elif snapshot.A_diff < -0.08:
            self.lambda_A = max(0.1, self.lambda_A - 0.03)
            self.lambda_D = min(0.6, self.lambda_D + 0.03)
            tuned = True
            self._log("A值回落，降低λ_A释放发展空间", snapshot)
        if snapshot.D_volatility > 0.15:
            self.lambda_U = min(0.6, self.lambda_U + 0.05)
            self.lambda_D = max(0.2, self.lambda_D - 0.03)
            tuned = True
            self._log("D值波动过大，提高λ_U稳定生态", snapshot)
        if snapshot.H_trend == "falling":
            if snapshot.metrics.H < 0.3:
                self.lambda_U, self.lambda_D, self.lambda_A = 0.4, 0.4, 0.2
                tuned = True
                self._log("H值持续下降至危险区，权重重置为默认平衡态", snapshot)
        if snapshot.metrics.H > 0.85 and not tuned:
            self._log("高谐振态，权重保持", snapshot)

    def _log(self, reason: str, snap: PhotonStateSnapshot):
        self.tuning_log.append({
            "time": time.time(), "reason": reason,
            "lambdas": {
                "lambda_U": round(self.lambda_U, 3),
                "lambda_D": round(self.lambda_D, 3),
                "lambda_A": round(self.lambda_A, 3)
            },
            "H": round(snap.metrics.H, 3),
            "A": round(snap.metrics.A, 3),
            "A_diff": round(snap.A_diff, 3),
            "D_vol": round(snap.D_volatility, 3)
        })

    def get_health_report(self) -> dict:
        if not self.state_history:
            return {"status": "no_data", "message": "尚无快照数据"}
        latest = self.state_history[-1]
        recent = self.state_history[-20:] if len(self.state_history) >= 20 else self.state_history
        avg_H = np.mean([s.metrics.H for s in recent])
        avg_A = np.mean([s.metrics.A for s in recent])
        return {
            "status": "healthy" if latest.metrics.H > 0.6 else "warning" if latest.metrics.H > 0.3 else "critical",
            "current_H": round(latest.metrics.H, 3),
            "current_A": round(latest.metrics.A, 3),
            "current_D": round(latest.metrics.D, 3),
            "current_U": round(latest.metrics.U, 3),
            "avg_H_20s": round(avg_H, 3),
            "avg_A_20s": round(avg_A, 3),
            "H_trend": latest.H_trend,
            "H_driven_by": latest.H_driven_by,
            "anomaly_count_24h": len([a for a in self.anomaly_log if time.time() - a["timestamp"] < 86400]),
            "current_lambdas": {
                "lambda_U": round(self.lambda_U, 3),
                "lambda_D": round(self.lambda_D, 3),
                "lambda_A": round(self.lambda_A, 3)
            },
            "tuning_count": len(self.tuning_log),
            "snapshot_count": len(self.state_history)
        }
