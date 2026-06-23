import pytest

from framework.assertions.response_assertions import assert_response_has_json, assert_status_code


@pytest.mark.booking
@pytest.mark.filters
def test_get_booking_ids(booking_client):
    response = booking_client.get_booking_ids()

    assert_status_code(response, 200)
    assert_response_has_json(response)
    assert isinstance(response.json(), list)


@pytest.mark.booking
@pytest.mark.filters
def test_get_booking_ids_by_name_filter(booking_client, default_booking):
    create_response = booking_client.create_booking(default_booking)
    booking_id = create_response.json()["bookingid"]

    response = booking_client.get_booking_ids(
        firstname=default_booking.firstname,
        lastname=default_booking.lastname,
    )

    assert_status_code(response, 200)
    returned_ids = [item["bookingid"] for item in response.json()]
    assert booking_id in returned_ids


@pytest.mark.booking
@pytest.mark.filters
def test_get_booking_ids_by_date_filter(booking_client, default_booking):
    response = booking_client.get_booking_ids(
        checkin=default_booking.bookingdates.checkin.isoformat(),
        checkout=default_booking.bookingdates.checkout.isoformat(),
    )

    assert_status_code(response, 200)
    assert_response_has_json(response)
    assert isinstance(response.json(), list)
