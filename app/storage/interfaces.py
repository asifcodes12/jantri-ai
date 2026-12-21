from typing import Protocol

from app.domain.models import Reading


class ReadingRepository(Protocol):
    def save(self, reading: Reading) -> None: ...
    def recent(self, limit: int = 20) -> list[Reading]: ...
