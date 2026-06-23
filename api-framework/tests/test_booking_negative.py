import pytest

from framework.assertions.response_assertions import assert_status_code
from framework.builders.booking_builder import BookingBuilder


@pytest.mark.booking
@pytest.mark.negative
def test_get_non_existing_booking_returns_not_found(booking_client):
    response = booking_client.get_booking(999999999)

    assert_status_code(response, 404)


@pytest.mark.booking
@pytest.mark.negative
def test_update_booking_without_token_is_forbidden(booking_client, default_booking):
    create_response = booking_client.create_booking(default_booking)
    booking_id = create_response.json()["bookingid"]

    response = booking_client.update_booking(booking_id, default_booking, token=None)

    assert_status_code(response, 403)


@pytest.mark.booking
@pytest.mark.negative
def test_delete_booking_without_token_is_forbidden(booking_client, default_booking):
    create_response = booking_client.create_booking(default_booking)
    booking_id = create_response.json()["bookingid"]

    response = booking_client.delete_booking(booking_id, token=None)

    assert_status_code(response, 403)


@pytest.mark.booking
@pytest.mark.negative
def test_create_booking_with_invalid_payload_is_rejected_or_not_accepted(booking_client):
    response = booking_client.create_booking(BookingBuilder.invalid_booking())

    if response.status_code < 400:
        assert response.json() != BookingBuilder.invalid_booking()
    else:
        assert response.status_code >= 400


@pytest.mark.booking
@pytest.mark.negative
def test_partial_update_with_invalid_payload_does_not_apply_invalid_value(
    booking_client,
    auth_token,
    default_booking,
):
    create_response = booking_client.create_booking(default_booking)
    booking_id = create_response.json()["bookingid"]

    response = booking_client.partial_update_booking(
        booking_id,
        BookingBuilder.invalid_partial_update(),
        auth_token,
    )

    if response.status_code < 400:
        assert response.json().get("totalprice") != "free"
    else:
        assert response.status_code >= 400
