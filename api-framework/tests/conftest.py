import pytest
from requests import Session

from framework.builders.auth_builder import AuthBuilder
from framework.builders.booking_builder import BookingBuilder
from framework.clients.auth_client import AuthClient
from framework.clients.booking_client import BookingClient
from framework.clients.ping_client import PingClient
from framework.config.settings import Settings, get_settings
from framework.models.auth import AuthResponse
from framework.models.booking import Booking


@pytest.fixture(scope="session")
def settings() -> Settings:
    return get_settings()


@pytest.fixture
def session() -> Session:
    with Session() as session:
        yield session


@pytest.fixture
def auth_client(settings: Settings, session: Session) -> AuthClient:
    return AuthClient(settings=settings, session=session)


@pytest.fixture
def booking_client(settings: Settings, session: Session) -> BookingClient:
    return BookingClient(settings=settings, session=session)


@pytest.fixture
def ping_client(settings: Settings, session: Session) -> PingClient:
    return PingClient(settings=settings, session=session)


@pytest.fixture
def auth_token(auth_client: AuthClient) -> str:
    response = auth_client.create_token(AuthBuilder.valid_admin().build())
    auth_response = AuthResponse.model_validate(response.json())
    return auth_response.token


@pytest.fixture
def default_booking() -> Booking:
    return BookingBuilder.default_booking().build()
