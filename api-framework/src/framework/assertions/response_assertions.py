from requests import Response


def assert_status_code(response: Response, expected_code: int) -> None:
    assert response.status_code == expected_code, (
        f"Expected status {expected_code}, got {response.status_code}. Body: {response.text}"
    )


def assert_response_has_json(response: Response) -> None:
    try:
        response.json()
    except ValueError as exc:
        raise AssertionError(f"Expected JSON response, got: {response.text}") from exc
