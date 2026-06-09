"""光因子账本 SQL 实现 —— 持久化存储"""
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from .ledger import PhotonLedger
import uuid

class SQLPhotonLedger(PhotonLedger):
    def __init__(self, session_factory):
        self.session_factory = session_factory

    async def get_balance(self, agent_id: str) -> float:
        async with self.session_factory() as session:
            from scheduler.models import PhotonAccount
            result = await session.execute(
                select(PhotonAccount).where(PhotonAccount.agent_id == agent_id)
            )
            account = result.scalar_one_or_none()
            if account is None:
                return 0.0
            return account.balance

    async def debit(self, agent_id: str, amount: float, request_id: str) -> str:
        async with self.session_factory() as session:
            from scheduler.models import PhotonAccount, PhotonTransaction
            result = await session.execute(
                select(PhotonAccount).where(PhotonAccount.agent_id == agent_id)
            )
            account = result.scalar_one_or_none()
            if account is None:
                account = PhotonAccount(agent_id=agent_id, balance=100.0)
                session.add(account)
            if account.balance < amount:
                raise ValueError(f"Insufficient balance for {agent_id}")
            account.balance -= amount
            audit_id = f"txn_{uuid.uuid4().hex[:12]}"
            txn = PhotonTransaction(
                audit_id=audit_id, agent_id=agent_id, amount=amount,
                request_id=request_id, transaction_type="debit"
            )
            session.add(txn)
            await session.commit()
            return audit_id

    async def credit(self, agent_id: str, amount: float, reason: str = "mint") -> str:
        async with self.session_factory() as session:
            from scheduler.models import PhotonAccount, PhotonTransaction
            result = await session.execute(
                select(PhotonAccount).where(PhotonAccount.agent_id == agent_id)
            )
            account = result.scalar_one_or_none()
            if account is None:
                account = PhotonAccount(agent_id=agent_id, balance=0.0)
                session.add(account)
            account.balance += amount
            audit_id = f"txn_{uuid.uuid4().hex[:12]}"
            txn = PhotonTransaction(
                audit_id=audit_id, agent_id=agent_id, amount=amount,
                request_id=reason, transaction_type="credit"
            )
            session.add(txn)
            await session.commit()
            return audit_id
