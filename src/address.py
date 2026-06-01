class Address:
    def __init__(self, street: str, city: str, zip_code: str):
        if not street or not street.strip():
            raise ValueError("Street cannot be empty")
        if not city or not city.strip():
            raise ValueError("City cannot be empty")
        if not zip_code or not zip_code.strip():
            raise ValueError("Zip code cannot be empty")
        self.street = street.strip()
        self.city = city.strip()
        self.zip_code = zip_code.strip()

    def full_address(self) -> str:
        return f"{self.street}, {self.zip_code} {self.city}"

    def is_same_city(self, other: "Address") -> bool:
        return self.city.lower() == other.city.lower()
