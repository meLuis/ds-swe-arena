from .solution import LinkedList


def test_appends_and_prepends() -> None:
    linked = LinkedList()
    linked.append("b")
    linked.prepend("a")
    linked.append("c")
    assert linked.to_list() == ["a", "b", "c"]
    assert linked.size() == 3


def test_removes_only_first_match() -> None:
    linked = LinkedList()
    for value in [1, 2, 2, 3]:
        linked.append(value)
    assert linked.remove_first(2) is True
    assert linked.to_list() == [1, 2, 3]


def test_handles_missing_value() -> None:
    linked = LinkedList()
    assert linked.remove_first("missing") is False
    assert linked.to_list() == []
