import json
from pathlib import Path

import pytest
from jsonschema import validate

from framework.assertions.booking_assertions import (
    assert_booking_id_present,
    assert_booking_matches,
)
from framework.assertions.response_assertions import assert_status_code
from framework.builders.booking_builder import BookingBuilder
from framework.flows.booking_flow import BookingFlow
from framework.models.booking import Booking
from framework.models.responses import CreateBookingResponse


@pytest.mark.smoke
@pytest.mark.booking
def test_create_booking(booking_client, default_booking):
    response = booking_client.create_booking(default_booking)

    assert_status_code(response, 200)
    assert_booking_id_present(response)
    create_response = CreateBookingResponse.model_validate(response.json())
    assert_booking_matches(create_response.booking, default_booking)
    schema = json.loads(Path("src/framework/schemas/booking_schema.json").read_text())
    validate(instance=response.json(), schema=schema)


@pytest.mark.booking
@pytest.mark.crud
def test_full_booking_lifecycle(booking_client, auth_token, default_booking):
    flow = BookingFlow(booking_client, auth_token)
    booking_id, created_booking = flow.create_booking(default_booking)
    assert_booking_matches(created_booking, default_booking)

    get_response = booking_client.get_booking(booking_id)
    assert_status_code(get_response, 200)
    assert_booking_matches(Booking.model_validate(get_response.json()), default_booking)

    updated_booking = BookingBuilder.default_booking().with_firstname("Antonio").build()
    update_response = booking_client.update_booking(booking_id, updated_booking, auth_token)
    assert_status_code(update_response, 200)
    assert_booking_matches(Booking.model_validate(update_response.json()), updated_booking)

    partial_update = BookingBuilder.partial_update().with_firstname("Updated").build()
    patch_response = booking_client.partial_update_booking(booking_id, partial_update, auth_token)
    assert_status_code(patch_response, 200)
    assert Booking.model_validate(patch_response.json()).firstname == "Updated"

    delete_response = booking_client.delete_booking(booking_id, auth_token)
    assert_status_code(delete_response, 201)

    deleted_get_response = booking_client.get_booking(booking_id)
    assert_status_code(deleted_get_response, 404)
