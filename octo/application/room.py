from dataclasses import dataclass


@dataclass
class Room:
    etage: int
    room_number: int
    price: float

    def set_price(self, new_price: float) -> float:
        self.price = new_price

    def get_etage(self) -> int:
        return self.etage
