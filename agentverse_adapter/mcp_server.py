"""MCP 服务器实现"""
from fastapi import FastAPI
from photon_core.beacon import AccessRequest
import httpx

app = FastAPI(title="Photon MCP Server")

@app.post("/mcp/access")
async def mcp_access(request: AccessRequest):
    async with httpx.AsyncClient() as client:
        resp = await client.post(
            "http://localhost:8000/v1/access/request",
            json=request.dict()
        )
    if resp.status_code == 200:
        return resp.json()
    return {"allowed": False, "reason": "Scheduler unavailable"}

@app.get("/health")
async def health():
    return {"status": "ok", "service": "Photon MCP Server"}
