from typing import Protocol


class IRoomRepository(Protocol):
    def get_all_rooms(): ...
    
    def modification_prix(): ...
