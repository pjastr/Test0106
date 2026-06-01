class Wallet:
    def __init__(self, balance: float = 0.0):
        if balance < 0:
            raise ValueError("Initial balance cannot be negative")
        self._balance = balance
        self._history: list[tuple[str, float]] = []

    @property
    def balance(self) -> float:
        return self._balance

    @property
    def history(self) -> list[tuple[str, float]]:
        return list(self._history)

    def deposit(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Deposit amount must be positive")
        self._balance += amount
        self._history.append(("deposit", amount))

    def withdraw(self, amount: float) -> None:
        if amount <= 0:
            raise ValueError("Withdrawal amount must be positive")
        if amount > self._balance:
            raise ValueError("Insufficient funds")
        self._balance -= amount
        self._history.append(("withdrawal", amount))

    def transfer_to(self, other: "Wallet", amount: float) -> None:
        self.withdraw(amount)
        other.deposit(amount)
