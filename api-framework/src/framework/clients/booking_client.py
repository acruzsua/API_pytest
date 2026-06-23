from typing import Any

from requests import Response

from framework.clients.base_client import BaseClient
from framework.models.booking import Booking, PartialBooking


class BookingClient(BaseClient):
    def get_booking_ids(
        self,
        *,
        firstname: str | None = None,
        lastname: str | None = None,
        checkin: str | None = None,
        checkout: str | None = None,
    ) -> Response:
        params = {
            key: value
            for key, value in {
                "firstname": firstname,
                "lastname": lastname,
                "checkin": checkin,
                "checkout": checkout,
            }.items()
            if value is not None
        }
        return self.get("/booking", params=params or None)

    def get_booking(self, booking_id: int) -> Response:
        return self.get(f"/booking/{booking_id}")

    def create_booking(self, booking: Booking | dict[str, Any]) -> Response:
        return self.post("/booking", json_body=booking)

    def update_booking(
        self,
        booking_id: int,
        booking: Booking | dict[str, Any],
        token: str | None,
    ) -> Response:
        return self.put(f"/booking/{booking_id}", json_body=booking, token=token)

    def partial_update_booking(
        self,
        booking_id: int,
        booking: PartialBooking | dict[str, Any],
        token: str | None,
    ) -> Response:
        return self.patch(f"/booking/{booking_id}", json_body=booking, token=token)

    def delete_booking(self, booking_id: int, token: str | None) -> Response:
        return self.delete(f"/booking/{booking_id}", token=token)
