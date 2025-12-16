from octo.application.hotel import Hotel


def test_retrieve_all_hotel_rooms() -> None:
    number_of_rooms = 2
    hotel = Hotel(name="Octo", number_of_rooms=number_of_rooms)

    result = hotel.retrieve_hotel_rooms()

    assert len(result) == number_of_rooms
