from src.address import Address
from src.wallet import Wallet


class Person:
    def __init__(self, first_name: str, last_name: str, age: int, address: Address):
        if not first_name or not first_name.strip():
            raise ValueError("First name cannot be empty")
        if not last_name or not last_name.strip():
            raise ValueError("Last name cannot be empty")
        if age < 0:
            raise ValueError("Age cannot be negative")
        self.first_name = first_name.strip()
        self.last_name = last_name.strip()
        self.age = age
        self.address = address
        self.wallet = Wallet()

    @property
    def full_name(self) -> str:
        return f"{self.first_name} {self.last_name}"

    def is_adult(self) -> bool:
        return self.age >= 18

    def lives_in_same_city(self, other: "Person") -> bool:
        return self.address.is_same_city(other.address)

    def pay(self, other: "Person", amount: float) -> None:
        if not self.is_adult():
            raise PermissionError("Minors cannot make payments")
        self.wallet.transfer_to(other.wallet, amount)

    def move_to(self, new_address: Address) -> None:
        self.address = new_address
