from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date

from faker import Faker

from framework.models.booking import Booking, BookingDates, PartialBooking
from framework.utils.date_utils import today_plus

fake = Faker()


@dataclass
class BookingBuilder:
    firstname: str | None = field(default_factory=fake.first_name)
    lastname: str | None = field(default_factory=fake.last_name)
    totalprice: int | None = 150
    depositpaid: bool | None = True
    checkin: date | None = field(default_factory=lambda: today_plus(7))
    checkout: date | None = field(default_factory=lambda: today_plus(10))
    additionalneeds: str | None = "Breakfast"
    partial: bool = False

    @classmethod
    def default_booking(cls) -> BookingBuilder:
        return cls()

    @classmethod
    def partial_update(cls) -> BookingBuilder:
        return cls(
            firstname=None,
            lastname=None,
            totalprice=None,
            depositpaid=None,
            checkin=None,
            checkout=None,
            additionalneeds=None,
            partial=True,
        )

    @classmethod
    def invalid_booking(cls) -> dict[str, object]:
        return {
            "firstname": "",
            "lastname": "",
            "totalprice": "expensive",
            "depositpaid": "sometimes",
            "bookingdates": {"checkin": "not-a-date"},
        }

    @classmethod
    def invalid_partial_update(cls) -> dict[str, object]:
        return {"totalprice": "free"}

    def with_firstname(self, firstname: str) -> BookingBuilder:
        self.firstname = firstname
        return self

    def with_lastname(self, lastname: str) -> BookingBuilder:
        self.lastname = lastname
        return self

    def with_total_price(self, total_price: int) -> BookingBuilder:
        self.totalprice = total_price
        return self

    def with_deposit_paid(self, deposit_paid: bool) -> BookingBuilder:
        self.depositpaid = deposit_paid
        return self

    def with_dates(self, checkin: date, checkout: date) -> BookingBuilder:
        self.checkin = checkin
        self.checkout = checkout
        return self

    def with_additional_needs(self, additional_needs: str | None) -> BookingBuilder:
        self.additionalneeds = additional_needs
        return self

    def build(self) -> Booking | PartialBooking:
        if self.partial:
            return PartialBooking(
                firstname=self.firstname,
                lastname=self.lastname,
                totalprice=self.totalprice,
                depositpaid=self.depositpaid,
                bookingdates=self._booking_dates_or_none(),
                additionalneeds=self.additionalneeds,
            )

        return Booking(
            firstname=self.firstname or "",
            lastname=self.lastname or "",
            totalprice=self.totalprice or 0,
            depositpaid=bool(self.depositpaid),
            bookingdates=BookingDates(checkin=self.checkin, checkout=self.checkout),
            additionalneeds=self.additionalneeds,
        )

    def _booking_dates_or_none(self) -> BookingDates | None:
        if self.checkin is None or self.checkout is None:
            return None
        return BookingDates(checkin=self.checkin, checkout=self.checkout)
