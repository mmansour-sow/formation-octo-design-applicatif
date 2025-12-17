from octo.application.retrieve_hotel_rooms_service import retrieve_hotel_rooms
from octo.tests.adapters.room_repository_stub import RoomRepositoryStub


def test_retrieve_all_hotel_rooms() -> None:
    repo = RoomRepositoryStub()

    result = retrieve_hotel_rooms(repo)

    assert len(result) == 1
