from requests import Response

from framework.models.booking import Booking
from framework.models.responses import CreateBookingResponse


def assert_booking_id_present(response: Response) -> None:
    payload = CreateBookingResponse.model_validate(response.json())
    assert payload.bookingid is not None, "Expected bookingid in create booking response"
    assert payload.bookingid > 0, "Expected bookingid to be a positive integer"


def assert_booking_matches(actual: Booking, expected: Booking) -> None:
    assert actual.model_dump(mode="json") == expected.model_dump(mode="json")
