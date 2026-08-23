from pathlib import Path

import pytest

from .solution import StudyTracker


def test_records_routes_and_minutes() -> None:
    tracker = StudyTracker()
    tracker.complete("python/01", 30)
    tracker.complete("algorithms/01", 45)
    assert tracker.completed_routes() == ["python/01", "algorithms/01"]
    assert tracker.total_minutes() == 75


@pytest.mark.parametrize(
    "route,minutes", [("", 10), ("python/01", 0), ("python/01", -1)]
)
def test_validates_completion(route: str, minutes: int) -> None:
    with pytest.raises(ValueError):
        StudyTracker().complete(route, minutes)


def test_round_trip_json(tmp_path: Path) -> None:
    destination = tmp_path / "progress.json"
    tracker = StudyTracker()
    tracker.complete("python/01", 30)
    tracker.save(destination)
    loaded = StudyTracker.load(destination)
    assert loaded.completed_routes() == ["python/01"]
    assert loaded.total_minutes() == 30
