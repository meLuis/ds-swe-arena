import pytest

from .solution import shortest_path


def test_finds_route_around_wall() -> None:
    grid = [[0, 0, 0], [1, 1, 0], [0, 0, 0]]
    assert shortest_path(grid, (0, 0), (2, 2)) == 4


def test_handles_unreachable_and_same_position() -> None:
    assert shortest_path([[0, 1], [1, 0]], (0, 0), (1, 1)) is None
    assert shortest_path([[0]], (0, 0), (0, 0)) == 0


def test_validates_grid_and_positions() -> None:
    with pytest.raises(ValueError):
        shortest_path([], (0, 0), (0, 0))
    with pytest.raises(ValueError):
        shortest_path([[0]], (1, 0), (0, 0))
    with pytest.raises(ValueError):
        shortest_path([[1]], (0, 0), (0, 0))
