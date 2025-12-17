from typing import List

from octo.application.ports.room_repository import IRoomRepository
from octo.application.room import Room


def retrieve_hotel_rooms(room_repository: IRoomRepository) -> List[Room]:
    return room_repository.get_all_rooms()
