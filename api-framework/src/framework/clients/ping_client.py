from requests import Response

from framework.clients.base_client import BaseClient


class PingClient(BaseClient):
    def ping(self) -> Response:
        return self.get("/ping")
