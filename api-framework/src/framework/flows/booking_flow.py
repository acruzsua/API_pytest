from framework.clients.booking_client import BookingClient
from framework.models.booking import Booking, PartialBooking
from framework.models.responses import CreateBookingResponse


class BookingFlow:
    def __init__(self, booking_client: BookingClient, token: str) -> None:
        self.booking_client = booking_client
        self.token = token

    def create_booking(self, booking: Booking) -> tuple[int, Booking]:
        response = self.booking_client.create_booking(booking)
        created = CreateBookingResponse.model_validate(response.json())
        return created.bookingid, created.booking

    def create_and_get_booking(self, booking: Booking) -> tuple[int, Booking]:
        booking_id, _ = self.create_booking(booking)
        response = self.booking_client.get_booking(booking_id)
        return booking_id, Booking.model_validate(response.json())

    def create_update_delete_booking(
        self,
        original_booking: Booking,
        updated_booking: Booking,
        partial_update: PartialBooking,
    ) -> int:
        booking_id, _ = self.create_booking(original_booking)
        self.booking_client.update_booking(booking_id, updated_booking, self.token)
        self.booking_client.partial_update_booking(booking_id, partial_update, self.token)
        self.booking_client.delete_booking(booking_id, self.token)
        return booking_id
