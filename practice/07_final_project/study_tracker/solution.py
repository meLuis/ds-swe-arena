"""Study tracker domain."""

from pathlib import Path


class StudyTracker:
    def __init__(self) -> None:
        raise NotImplementedError

    def complete(self, route: str, minutes: int) -> None:
        raise NotImplementedError

    def completed_routes(self) -> list[str]:
        raise NotImplementedError

    def total_minutes(self) -> int:
        raise NotImplementedError

    def save(self, destination: Path) -> None:
        raise NotImplementedError

    @classmethod
    def load(cls, source: Path) -> "StudyTracker":
        raise NotImplementedError
