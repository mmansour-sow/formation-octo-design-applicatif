from typing import List

from octo.application.ports.room_repository import IRoomRepository
from octo.application.room import Room


class RoomRepositoryStub(IRoomRepository):
    def get_all_rooms(self) -> List[Room]:
        return [Room(etage=0, room_number=1, price=50)]
