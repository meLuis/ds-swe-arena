from .solution import BinarySearchTree


def test_inserts_searches_and_traverses_in_order() -> None:
    tree = BinarySearchTree()
    for value in [5, 3, 7, 2, 4, 6, 8]:
        tree.insert(value)
    assert tree.contains(4) is True
    assert tree.contains(9) is False
    assert tree.in_order() == [2, 3, 4, 5, 6, 7, 8]


def test_empty_tree() -> None:
    tree = BinarySearchTree()
    assert tree.contains(1) is False
    assert tree.in_order() == []


def test_ignores_duplicates() -> None:
    tree = BinarySearchTree()
    tree.insert(2)
    tree.insert(2)
    assert tree.in_order() == [2]
