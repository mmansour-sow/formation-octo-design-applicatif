from dataclasses import dataclass
from typing import List

from octo.application.room import Room


@dataclass
class Hotel:
    name: str
    number_of_rooms: int

    def retrieve_hotel_rooms(self) -> List[Room]:
        return [Room() for _ in range(self.number_of_rooms)]
