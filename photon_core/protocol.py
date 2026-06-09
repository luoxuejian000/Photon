"""合规访问协议 —— 实践介入论核心"""
import json, time, httpx
from typing import Optional
from cryptography.hazmat.primitives.asymmetric import ec
from cryptography.hazmat.primitives import hashes, serialization
from .beacon import IdentityToken, AccessRequest, AccessGrant, Intent, DataLayer

class PhotonProtocol:
    def __init__(self, agent_id: str, private_key: ec.EllipticCurvePrivateKey, scheduler_api: str):
        self.agent_id = agent_id
        self.private_key = private_key
        self.public_key_pem = private_key.public_key().public_bytes(
            encoding=serialization.Encoding.PEM,
            format=serialization.PublicFormat.SubjectPublicKeyInfo
        ).decode()
        self.scheduler_api = scheduler_api.rstrip('/')

    def _sign(self, data: dict) -> str:
        message = json.dumps(data, sort_keys=True).encode()
        signature = self.private_key.sign(message, ec.ECDSA(hashes.SHA256()))
        return signature.hex()

    async def request_access(self, target_url: str, intent: Intent,
                             requested_layer: DataLayer) -> AccessGrant:
        identity = IdentityToken(
            agent_id=self.agent_id,
            public_key=self.public_key_pem,
            issued_at=time.time(),
            expires_at=time.time() + 3600
        )
        req = AccessRequest(
            agent_id=self.agent_id,
            target_url=target_url,
            intent=intent,
            requested_layer=requested_layer,
            identity_token=identity
        )
        data = req.dict(exclude={'identity_token': {'signature'}})
        req.identity_token.signature = self._sign(data)
        async with httpx.AsyncClient() as client:
            resp = await client.post(
                f"{self.scheduler_api}/v1/access/request",
                json=req.dict()
            )
            if resp.status_code == 200:
                return AccessGrant(**resp.json())
            return AccessGrant(allowed=False, reason=f"Scheduler error: {resp.status_code}")
