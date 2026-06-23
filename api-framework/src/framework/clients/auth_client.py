from requests import Response

from framework.clients.base_client import BaseClient
from framework.models.auth import AuthRequest


class AuthClient(BaseClient):
    def create_token(self, payload: AuthRequest) -> Response:
        return self.post("/auth", json_body=payload)
