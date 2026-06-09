"""谐振评估器 —— 谐振调谐论工程实现"""
import networkx as nx
import numpy as np
from .beacon import HarmonyMetrics

class HarmonyEvaluator:
    @staticmethod
    def evaluate_network(G: nx.Graph, edge_weight_attr: str = "weight",
                         lambda_U: float = 0.4, lambda_D: float = 0.4,
                         lambda_A: float = 0.2) -> HarmonyMetrics:
        positive_edges = [(u,v) for u,v,d in G.edges(data=True) if d.get(edge_weight_attr,0) > 0]
        G_pos = nx.Graph()
        G_pos.add_edges_from(positive_edges)
        largest_cc = 0
        if G_pos.number_of_nodes() > 0:
            largest_cc = max(len(c) for c in nx.connected_components(G_pos))
        U = largest_cc / max(G.number_of_nodes(), 1)

        total_abs, neg_abs = 0.0, 0.0
        for u,v,d in G.edges(data=True):
            w = d.get(edge_weight_attr,0)
            total_abs += abs(w)
            if w < 0: neg_abs += abs(w)
        A = neg_abs / total_abs if total_abs > 0 else 0.0

        bridge = 0
        if G.number_of_edges() > 0:
            try:
                import community
                partition = community.best_partition(G, weight=edge_weight_attr)
            except ImportError:
                partition = {n: hash(n) % 5 for n in G.nodes()}
            for u,v in G.edges():
                if partition.get(u,0) != partition.get(v,0):
                    bridge += 1
        D = bridge / max(G.number_of_edges(), 1)

        m = HarmonyMetrics(U=U, D=D, A=A, lambda_U=lambda_U, lambda_D=lambda_D, lambda_A=lambda_A)
        m.recalc()
        return m
