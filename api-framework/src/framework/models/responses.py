from pydantic import BaseModel, ConfigDict

from framework.models.booking import Booking


class BookingIdResponse(BaseModel):
    bookingid: int

    model_config = ConfigDict(extra="ignore")


class CreateBookingResponse(BaseModel):
    bookingid: int
    booking: Booking

    model_config = ConfigDict(extra="ignore")
