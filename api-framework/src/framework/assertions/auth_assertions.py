from requests import Response

from framework.models.auth import AuthResponse


def assert_token_present(response: Response) -> None:
    payload = AuthResponse.model_validate(response.json())
    assert payload.token, "Expected authentication token in response"
