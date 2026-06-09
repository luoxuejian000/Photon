"""基础动态调谐引擎（保留兼容性）"""
import time, numpy as np
from typing import List, Dict, Optional, Tuple
from dataclasses import dataclass, field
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
    H_driven_by: str = "balanced"

class PhotonTuningEngine:
    def __init__(self, initial_lambdas: Tuple[float, float, float] = (0.4, 0.4, 0.2)):
        self.lambda_U, self.lambda_D, self.lambda_A = initial_lambdas
        self.state_history: List[PhotonStateSnapshot] = []
        self.tuning_log: List[Dict] = []

    def take_snapshot(self, G, ledger, agents: List[str]) -> PhotonStateSnapshot:
        from .harmony import HarmonyEvaluator
        metrics = HarmonyEvaluator.evaluate_network(G, lambda_U=self.lambda_U,
                                                     lambda_D=self.lambda_D, lambda_A=self.lambda_A)
        A_diff, D_vol, H_driven = 0.0, 0.0, "balanced"
        if self.state_history:
            last = self.state_history[-1]
            A_diff = metrics.A - last.metrics.A
            D_vals = [s.metrics.D for s in self.state_history[-10:]]
            D_vol = float(np.std(D_vals)) if D_vals else 0.0
            dU = self.lambda_U * (metrics.U - last.metrics.U)
            dD = self.lambda_D * (metrics.D - last.metrics.D)
            dA = -self.lambda_A * (metrics.A - last.metrics.A)
            best = max(abs(dU), abs(dD), abs(dA))
            if best == abs(dU): H_driven = "U"
            elif best == abs(dD): H_driven = "D"
            else: H_driven = "A"
        snap = PhotonStateSnapshot(
            timestamp=time.time(), metrics=metrics,
            active_agents=len(agents), data_sources=G.number_of_nodes() - len(agents),
            A_diff=A_diff, D_volatility=D_vol, H_driven_by=H_driven
        )
        self.state_history.append(snap)
        return snap

    def auto_tune(self, snapshot: PhotonStateSnapshot):
        if snapshot.A_diff > 0.1:
            self.lambda_A = min(0.6, self.lambda_A + 0.05)
            self.lambda_U = max(0.2, self.lambda_U - 0.05)
            self._log("A值攀升，提高λ_A", snapshot)
        elif snapshot.A_diff < -0.05:
            self.lambda_A = max(0.1, self.lambda_A - 0.02)
            self.lambda_D = min(0.6, self.lambda_D + 0.02)
            self._log("A值回落，提高λ_D", snapshot)
        if snapshot.D_volatility > 0.15:
            self.lambda_U = min(0.6, self.lambda_U + 0.03)
            self._log("D值波动过大，加强λ_U", snapshot)
        if snapshot.metrics.H > 0.8:
            self._log("高谐振态，权重不变", snapshot)
        elif snapshot.metrics.H < 0.3:
            self.lambda_U, self.lambda_D, self.lambda_A = 0.4, 0.4, 0.2
            self._log("失谐，权重重置", snapshot)

    def _log(self, reason: str, snap: PhotonStateSnapshot):
        self.tuning_log.append({
            "time": time.time(), "reason": reason,
            "lambdas": (self.lambda_U, self.lambda_D, self.lambda_A),
            "H": snap.metrics.H, "A_diff": snap.A_diff
        })
