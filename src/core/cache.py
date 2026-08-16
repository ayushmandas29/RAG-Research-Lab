import time
import logging
from typing import Optional, Dict, Any

logger = logging.getLogger("rag.cache")


class SemanticCache:
    """
    High-performance retrieval and semantic query cache
    with TTL and invalidation policies.
    """

    def __init__(self, ttl_seconds: int = 3600):
        self.ttl = ttl_seconds
        self.cache: Dict[str, Dict[str, Any]] = {}

    def _make_key(self, query: str, tenant_id: str) -> str:
        return f"{tenant_id}:{query.strip().lower()}"

    def get(self, query: str, tenant_id: str) -> Optional[Dict[str, Any]]:
        key = self._make_key(query, tenant_id)
        entry = self.cache.get(key)
        
        if not entry:
            return None

        if time.time() - entry["timestamp"] > self.ttl:
            logger.info(f"Cache expired for query: '{query}' [Tenant: {tenant_id}]")
            del self.cache[key]
            return None

        logger.info(f"Cache HIT for query: '{query}' [Tenant: {tenant_id}]")
        return entry["data"]

    def set(self, query: str, tenant_id: str, data: Dict[str, Any]):
        key = self._make_key(query, tenant_id)
        self.cache[key] = {
            "timestamp": time.time(),
            "data": data
        }
        logger.info(f"Cache SET for query: '{query}' [Tenant: {tenant_id}]")

    def invalidate_tenant(self, tenant_id: str):
        prefix = f"{tenant_id}:"
        keys_to_del = [k for k in self.cache.keys() if k.startswith(prefix)]
        for k in keys_to_del:
            del self.cache[k]
        logger.info(f"Invalidated {len(keys_to_del)} cache entries for tenant '{tenant_id}'")
