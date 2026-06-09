"""光因子账本抽象接口"""
from abc import ABC, abstractmethod

class PhotonLedger(ABC):
    @abstractmethod
    async def get_balance(self, agent_id: str) -> float:
        ...
    @abstractmethod
    async def debit(self, agent_id: str, amount: float, request_id: str) -> str:
        ...
    def total_minted(self) -> float:
        return 0.0
    def average_balance(self) -> float:
        return 0.0
