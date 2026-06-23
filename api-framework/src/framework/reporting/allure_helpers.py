import json
from typing import Any

import allure
from requests import Response

SENSITIVE_KEYS = {"token", "cookie", "authorization"}


def mask_sensitive(value: str | None) -> str | None:
    if not value:
        return value
    if len(value) <= 8:
        return "****"
    return f"{value[:4]}****{value[-4:]}"


def mask_mapping(data: dict[str, Any]) -> dict[str, Any]:
    masked: dict[str, Any] = {}
    for key, value in data.items():
        if key.lower() in SENSITIVE_KEYS:
            masked[key] = mask_sensitive(str(value))
        else:
            masked[key] = value
    return masked


def attach_json(name: str, payload: Any) -> None:
    allure.attach(
        json.dumps(payload, indent=2, default=str),
        name=name,
        attachment_type=allure.attachment_type.JSON,
    )


def attach_response(response: Response) -> None:
    details = {
        "status_code": response.status_code,
        "elapsed_ms": round(response.elapsed.total_seconds() * 1000, 2),
        "url": response.url,
        "headers": mask_mapping(dict(response.headers)),
    }
    try:
        details["body"] = response.json()
    except ValueError:
        details["body"] = response.text
    attach_json("response", details)
