import json
import redis.asyncio as aioredis
from app.core.config import settings

redis_client = aioredis.from_url(settings.REDIS_URL)


async def get_cache(key: str) -> dict | None:
    try:
        data = await redis_client.get(key)
        if data:
            return json.loads(data)
    except Exception:
        pass
    return None


async def set_cache(key: str, value: dict | list, expire: int = 60) -> None:
    try:
        await redis_client.set(key, json.dumps(value, default=str), ex=expire)
    except Exception:
        pass


async def delete_cache(key: str) -> None:
    try:
        await redis_client.delete(key)
    except Exception:
        pass