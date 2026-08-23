import pytest

from .solution import BankAccount


def test_tracks_owner_deposit_and_withdrawal() -> None:
    account = BankAccount("Luis", 100)
    account.deposit(25)
    account.withdraw(40)
    assert account.owner == "Luis"
    assert account.balance == 85


def test_defaults_to_zero() -> None:
    assert BankAccount("Ana").balance == 0


@pytest.mark.parametrize("amount", [0, -1])
def test_rejects_non_positive_amount(amount: float) -> None:
    account = BankAccount("Ana", 10)
    with pytest.raises(ValueError):
        account.deposit(amount)
    with pytest.raises(ValueError):
        account.withdraw(amount)


def test_rejects_overdraw() -> None:
    with pytest.raises(ValueError):
        BankAccount("Ana", 10).withdraw(11)
