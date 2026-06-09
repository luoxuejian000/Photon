"""光因子令牌账本"""
from photon_core.ledger_sql import SQLPhotonLedger
from scheduler.core.database import async_session_maker

class PhotonTokenLedger(SQLPhotonLedger):
    def __init__(self):
        super().__init__(async_session_maker)
