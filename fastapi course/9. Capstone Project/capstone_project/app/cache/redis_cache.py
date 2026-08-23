import json
import os
import redis

REDIS_URL = os.getenv("REDIS_URL", "redis://localhost:6379/0")
_client = None

def client():
    global _client
    if _client is None:
        try:
            _client = redis.Redis.from_url(REDIS_URL, decode_responses=True)
            _client.ping()
        except Exception:
            _client = None
    return _client

def get_cached(key):
    c = client()
    if not c:
        return None
    try:
        value = c.get(key)
        return json.loads(value) if value else None
    except Exception:
        return None

def set_cached(key, value, ttl=3600):
    c = client()
    if not c:
        return
    try:
        c.setex(key, ttl, json.dumps(value))
    except Exception:
        pass
