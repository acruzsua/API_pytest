from __future__ import annotations

import time
from typing import Any

import requests
from pydantic import BaseModel
from requests import Response, Session

from framework.config.settings import Settings
from framework.exceptions.api_exceptions import ApiRequestError
from framework.reporting.allure_helpers import attach_json, attach_response, mask_mapping
from framework.utils.logger import get_logger


class BaseClient:
    def __init__(self, settings: Settings, session: Session | None = None) -> None:
        self.settings = settings
        self.session = session or requests.Session()
        self.logger = get_logger(self.__class__.__name__)

    @property
    def default_headers(self) -> dict[str, str]:
        return {"Accept": "application/json", "Content-Type": "application/json"}

    def auth_headers(self, token: str | None = None) -> dict[str, str]:
        if not token:
            return {}
        return {"Cookie": f"token={token}"}

    def get(
        self,
        path: str,
        *,
        params: dict[str, Any] | None = None,
        token: str | None = None,
    ) -> Response:
        return self._request("GET", path, params=params, token=token)

    def post(
        self,
        path: str,
        *,
        json_body: Any | None = None,
        token: str | None = None,
    ) -> Response:
        return self._request("POST", path, json_body=json_body, token=token)

    def put(self, path: str, *, json_body: Any, token: str | None = None) -> Response:
        return self._request("PUT", path, json_body=json_body, token=token)

    def patch(self, path: str, *, json_body: Any, token: str | None = None) -> Response:
        return self._request("PATCH", path, json_body=json_body, token=token)

    def delete(self, path: str, *, token: str | None = None) -> Response:
        return self._request("DELETE", path, token=token)

    def _request(
        self,
        method: str,
        path: str,
        *,
        params: dict[str, Any] | None = None,
        json_body: Any | None = None,
        token: str | None = None,
    ) -> Response:
        url = f"{self.settings.base_url.rstrip('/')}/{path.lstrip('/')}"
        headers = self.default_headers | self.auth_headers(token)
        payload = self._serialize_payload(json_body)
        request_details = {
            "method": method,
            "url": url,
            "params": params,
            "headers": mask_mapping(headers),
            "json": payload,
        }
        attach_json("request", request_details)

        started = time.perf_counter()
        try:
            response = self.session.request(
                method=method,
                url=url,
                params=params,
                json=payload,
                headers=headers,
                timeout=self.settings.api_timeout,
            )
        except requests.RequestException as exc:
            raise ApiRequestError(f"{method} {url} failed: {exc}") from exc

        elapsed_ms = (time.perf_counter() - started) * 1000
        self.logger.info("%s %s -> %s in %.2f ms", method, url, response.status_code, elapsed_ms)
        attach_response(response)
        return response

    def _serialize_payload(self, payload: Any) -> Any:
        if isinstance(payload, BaseModel):
            return payload.model_dump(mode="json", exclude_none=True)
        return payload
