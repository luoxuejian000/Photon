"""光信标解析器 —— 关系本体论工程实现"""
import httpx
from typing import Optional
from .beacon import PhotonBeacon

class BeaconFetcher:
    def __init__(self, http_client: Optional[httpx.AsyncClient] = None):
        self.client = http_client or httpx.AsyncClient(timeout=5.0)

    async def fetch(self, base_url: str) -> Optional[PhotonBeacon]:
        beacon_url = base_url.rstrip('/') + "/photon.beacon"
        try:
            resp = await self.client.get(beacon_url)
            if resp.status_code == 200:
                return PhotonBeacon(**resp.json())
        except Exception:
            pass
        return None
