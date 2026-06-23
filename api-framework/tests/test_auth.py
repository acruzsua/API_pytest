import json
from pathlib import Path

import pytest
from jsonschema import validate

from framework.assertions.auth_assertions import assert_token_present
from framework.assertions.response_assertions import assert_response_has_json, assert_status_code
from framework.builders.auth_builder import AuthBuilder


@pytest.mark.smoke
@pytest.mark.auth
def test_create_auth_token(auth_client):
    response = auth_client.create_token(AuthBuilder.valid_admin().build())

    assert_status_code(response, 200)
    assert_response_has_json(response)
    assert_token_present(response)
    schema = json.loads(Path("src/framework/schemas/auth_schema.json").read_text())
    validate(instance=response.json(), schema=schema)


@pytest.mark.auth
@pytest.mark.negative
def test_invalid_authentication_does_not_return_token(auth_client):
    response = auth_client.create_token(AuthBuilder.invalid_credentials().build())

    assert_status_code(response, 200)
    assert response.json() == {"reason": "Bad credentials"}
