"""数据库模型"""
from sqlalchemy import Column, String, Float, DateTime
from scheduler.core.database import Base
import datetime

class PhotonAccount(Base):
    __tablename__ = "photon_accounts"
    agent_id = Column(String, primary_key=True)
    balance = Column(Float, default=100.0)
    created_at = Column(DateTime, default=datetime.datetime.utcnow)
    updated_at = Column(DateTime, default=datetime.datetime.utcnow, onupdate=datetime.datetime.utcnow)

class PhotonTransaction(Base):
    __tablename__ = "photon_transactions"
    audit_id = Column(String, primary_key=True)
    agent_id = Column(String, index=True)
    amount = Column(Float)
    request_id = Column(String)
    transaction_type = Column(String)
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)

class DataSourceBeacon(Base):
    __tablename__ = "data_sources"
    url = Column(String, primary_key=True)
    owner = Column(String, index=True)
    open_layer_config = Column(String)
    last_seen = Column(DateTime, default=datetime.datetime.utcnow)
    trust_score = Column(Float, default=0.5)

class AccessAudit(Base):
    __tablename__ = "access_audits"
    id = Column(String, primary_key=True)
    agent_id = Column(String, index=True)
    target_url = Column(String)
    intent = Column(String)
    requested_layer = Column(String)
    allowed = Column(String)
    reason = Column(String)
    cost_photon = Column(Float, default=0.0)
    timestamp = Column(DateTime, default=datetime.datetime.utcnow)
