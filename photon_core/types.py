"""晶脉哲学公理的数据载体"""
from typing import Optional, List, Dict, Any
from pydantic import BaseModel, Field, field_validator
from datetime import datetime
from enum import Enum
import uuid

class DataLayer(str, Enum):
    OPEN = "open"
    SHADOW = "shadow"
    DARK = "dark"

class Intent(str, Enum):
    RESEARCH = "research"
    COMMERCIAL = "commercial"
    PERSONAL = "personal"

class PhotonBeacon(BaseModel):
    version: str = "1.0"
    owner: str
    data_layers: Dict[DataLayer, Dict[str, Any]]
    preferred_identities: List[str] = []
    rate_limit: int = 60
    photon_contract: Optional[str] = None

class IdentityToken(BaseModel):
    agent_id: str
    public_key: str
    issued_at: datetime
    expires_at: datetime
    signature: Optional[str] = None

class AccessRequest(BaseModel):
    request_id: str = Field(default_factory=lambda: str(uuid.uuid4()))
    agent_id: str
    target_url: str
    intent: Intent
    requested_layer: DataLayer
    timestamp: datetime = Field(default_factory=datetime.utcnow)
    identity_token: IdentityToken
    photon_balance_proof: Optional[str] = None

class AccessGrant(BaseModel):
    allowed: bool
    reason: str
    compliance_headers: Dict[str, str] = {}
    cost_photon: int = 0
    audit_id: str = ""

class HarmonyMetrics(BaseModel):
    U: float = Field(ge=0, le=1)
    D: float = Field(ge=0, le=1)
    A: float = Field(ge=0, le=1)
    H: float = Field(ge=0, le=1, default=0.0)
    lambda_U: float = 0.4
    lambda_D: float = 0.4
    lambda_A: float = 0.2
    calculation_timestamp: datetime = Field(default_factory=datetime.utcnow)

    def recalc(self):
        self.H = self.lambda_U * self.U + self.lambda_D * self.D - self.lambda_A * self.A
        self.H = max(0.0, min(1.0, self.H))
        return self
