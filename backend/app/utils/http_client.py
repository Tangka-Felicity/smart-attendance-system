import httpx
from typing import Optional

class HTTPClient:
    client: Optional[httpx.AsyncClient] = None

    @classmethod
    async def get_client(cls) -> httpx.AsyncClient:
        if cls.client is None:
            cls.client = httpx.AsyncClient(
                timeout=httpx.Timeout(20.0),
                limits=httpx.Limits(max_connections=100, max_keepalive_connections=20)
            )
        return cls.client

    @classmethod
    async def close_client(cls):
        if cls.client is not None:
            await cls.client.aclose()
            cls.client = None
