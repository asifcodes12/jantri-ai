from collections import deque

from app.domain.models import Reading


class InMemoryReadingRepository:
    """Free-hosting friendly. Swap for a MongoDB implementation later without touching callers."""

    def __init__(self, max_items: int = 200) -> None:
        self._items: deque[Reading] = deque(maxlen=max_items)

    def save(self, reading: Reading) -> None:
        self._items.append(reading)

    def recent(self, limit: int = 20) -> list[Reading]:
        return list(self._items)[-limit:][::-1]
