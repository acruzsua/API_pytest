import pytest

from framework.assertions.response_assertions import assert_status_code


@pytest.mark.smoke
def test_ping_returns_created_status(ping_client):
    response = ping_client.ping()

    assert_status_code(response, 201)
