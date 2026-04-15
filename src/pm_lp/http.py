from __future__ import annotations

import json
from typing import Any
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


class HttpRequestError(RuntimeError):
    """Raised when a Polymarket HTTP request fails."""


def fetch_json(url: str, timeout: float = 10.0) -> Any:
    request = Request(
        url,
        headers={
            "Accept": "application/json",
            "User-Agent": "pm-lp/0.1.0",
        },
    )
    try:
        with urlopen(request, timeout=timeout) as response:
            payload = response.read().decode("utf-8")
    except HTTPError as exc:
        raise HttpRequestError(f"HTTP {exc.code} for {url}") from exc
    except URLError as exc:
        raise HttpRequestError(f"Network error for {url}: {exc.reason}") from exc

    try:
        return json.loads(payload)
    except json.JSONDecodeError as exc:
        raise HttpRequestError(f"Invalid JSON from {url}") from exc
