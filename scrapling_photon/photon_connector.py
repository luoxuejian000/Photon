"""光因子连接器：为Scrapling提供合规守门能力"""
from typing import Optional
from scrapling import Request
from photon_core.protocol import PhotonProtocol
from photon_core.beacon import Intent, DataLayer, AccessGrant
from cryptography.hazmat.primitives.serialization import load_pem_private_key

class PhotonConnector:
    def __init__(self, agent_id: str, private_key_path: str, scheduler_url: str):
        self.agent_id = agent_id
        self.scheduler_url = scheduler_url
        with open(private_key_path, 'rb') as f:
            self.private_key = load_pem_private_key(f.read(), password=None)
        self.protocol = PhotonProtocol(agent_id, self.private_key, scheduler_url)
        self.cache: dict = {}

    async def check_url(self, url: str, intent: Intent = Intent.RESEARCH,
                        layer: DataLayer = DataLayer.SHADOW) -> AccessGrant:
        if url in self.cache:
            return self.cache[url]
        grant = await self.protocol.request_access(url, intent, layer)
        self.cache[url] = grant
        return grant

    def inject_headers(self, request: Request, grant: AccessGrant):
        for k, v in grant.compliance_headers.items():
            request.headers[k] = v

class PhotonSpiderMixin:
    photon_connector: Optional[PhotonConnector] = None
    default_intent = Intent.RESEARCH
    default_layer = DataLayer.SHADOW

    async def start_requests_photon(self):
        for url in self.start_urls:
            grant = await self.photon_connector.check_url(url, self.default_intent, self.default_layer)
            if grant.allowed:
                yield Request(url, headers=grant.compliance_headers)
