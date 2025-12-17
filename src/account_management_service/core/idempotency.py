"""In-memory idempotency store for preventing duplicate transactions."""
from typing import Any, Optional
from datetime import datetime, timedelta
import threading


class IdempotencyCache:
    """Thread-safe in-memory store for idempotency keys."""
    
    def __init__(self, ttl_minutes: int = 5):
        self._cache: dict[str, dict] = {}
        self._lock = threading.Lock()
        self._ttl = timedelta(minutes=ttl_minutes)
    
    def get(self, key: str) -> Optional[dict]:
        """Get cached response for idempotency key."""
        with self._lock:
            if key in self._cache:
                entry = self._cache[key]
                # Check if expired
                if datetime.utcnow() - entry["created_at"] > self._ttl:
                    del self._cache[key]
                    return None
                return entry["response"]
            return None
    
    def set(self, key: str, response: Any) -> None:
        """Store response for idempotency key."""
        with self._lock:
            self._cache[key] = {
                "response": response,
                "created_at": datetime.utcnow()
            }
    
    def exists(self, key: str) -> bool:
        """Check if key exists and is not expired."""
        return self.get(key) is not None


# Global singleton
idempotency_cache = IdempotencyCache()

