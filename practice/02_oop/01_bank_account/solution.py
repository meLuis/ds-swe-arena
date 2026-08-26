"""Bank account."""


class BankAccount:
    def __init__(self, owner: str, opening_balance: float = 0) -> None:
        if opening_balance < 0:
            raise ValueError("La cuenta no puede iniciar sobregirada")

        self._balance = opening_balance
        self._owner = owner

    @property
    def balance(self) -> float:
        return self._balance

    @property
    def owner(self) -> str:
        return self._owner

    def deposit(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Valor debe ser positivo")
        self._balance += amount

    def withdraw(self, amount: float) -> None:
        if amount <= 0 or (self._balance - amount) < 0:
            raise ValueError("Sobregiro o cantidad no positiva")
        self._balance -= amount
