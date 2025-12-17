from typing import List, Protocol

from octo.application.room import Room

class IRoomRepository(Protocol):
    def get_all_rooms(self) -> List[Room]: ...

    def modification_prix(): ...
