"""Scrapling + Photon 集成演示"""
import asyncio
from scrapling_photon.connector import PhotonConnector


async def demo():
    connector = PhotonConnector("demo-agent", "./keys/demo.pem", "http://localhost:8000")
    grant = await connector.check_url("https://example.com")
    print(f"Access: {grant.allowed}, Reason: {grant.reason}")


if __name__ == "__main__":
    asyncio.run(demo())
