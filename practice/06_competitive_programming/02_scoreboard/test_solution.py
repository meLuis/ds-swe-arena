from .solution import rank_players


def test_ranks_by_score_descending() -> None:
    assert rank_players({"Ana": 10, "Luis": 20, "Mia": 15}) == [
        "Luis",
        "Mia",
        "Ana",
    ]


def test_breaks_ties_alphabetically() -> None:
    assert rank_players({"Zoe": 10, "Ana": 10, "Mia": 10}) == [
        "Ana",
        "Mia",
        "Zoe",
    ]


def test_handles_empty_and_preserves_input() -> None:
    scores = {"Ana": 1}
    rank_players(scores)
    assert scores == {"Ana": 1}
    assert rank_players({}) == []
