from datetime import date

from pydantic import BaseModel, ConfigDict, Field


class BookingDates(BaseModel):
    checkin: date
    checkout: date

    model_config = ConfigDict(extra="forbid")


class Booking(BaseModel):
    firstname: str
    lastname: str
    totalprice: int = Field(ge=0)
    depositpaid: bool
    bookingdates: BookingDates
    additionalneeds: str | None = None

    model_config = ConfigDict(extra="forbid")


class PartialBooking(BaseModel):
    firstname: str | None = None
    lastname: str | None = None
    totalprice: int | None = Field(default=None, ge=0)
    depositpaid: bool | None = None
    bookingdates: BookingDates | None = None
    additionalneeds: str | None = None

    model_config = ConfigDict(extra="forbid")
