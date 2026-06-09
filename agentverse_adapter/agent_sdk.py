"""智能体侧 SDK"""
import httpx
from typing import Optional

class PhotonAgent:
    def __init__(self, agent_id: str, mcp_url: str = "http://localhost:8001"):
        self.agent_id = agent_id
        self.mcp_url = mcp_url.rstrip('/')

    async def fetch(self, url: str, intent: str = "research") -> dict:
        async with httpx.AsyncClient(timeout=10.0) as client:
            resp = await client.post(
                f"{self.mcp_url}/mcp/access",
                json={"agent_id": self.agent_id, "target_url": url, "intent": intent}
            )
        return resp.json()

    async def check_balance(self) -> dict:
        async with httpx.AsyncClient(timeout=5.0) as client:
            resp = await client.get(
                f"http://localhost:8000/v1/accounts/{self.agent_id}/balance"
            )
        return resp.json()
