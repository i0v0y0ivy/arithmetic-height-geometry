"""Read-only HTTP client for the public AHG archive. No request is made at import."""
from math import isfinite
import re
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen
from http.client import HTTPException
import json

_BASE = "https://arithmetic-height-geometry.tendersundae16.chatgpt.site/api/v1"
_MAX = 8 * 1024 * 1024


class APIError(RuntimeError):
    """Request or response error. For HTTP failures, status is the numeric code."""

    def __init__(self, message, *, status=None):
        self.status = status
        super().__init__(message)


def _identifier(value):
    if not isinstance(value, str) or not re.fullmatch(r"[a-zA-Z0-9][a-zA-Z0-9._-]*", value):
        raise ValueError("provide a record ID, e.g. AHG-03, rather than a URL")
    return value


def _positive(value, name):
    if type(value) is not int or value < 1:
        raise ValueError(f"{name} must be a positive integer")
    return value


class Client:
    """Query the live public archive. timeout is the socket timeout in seconds.

    Methods return JSON objects as Python dictionaries. Only call these methods
    with data suitable for the public service. For local proofs use ahg.theorem.
    """

    def __init__(self, *, timeout=15):
        if type(timeout) not in (int, float) or not isfinite(timeout) or timeout <= 0:
            raise ValueError("timeout must be a finite positive number")
        self.timeout = timeout

    def _get(self, path, **parameters):
        url = f"{_BASE}/{path}"
        if parameters:
            url += "?" + urlencode(parameters)
        request = Request(url, headers={"Accept": "application/json",
                                        "User-Agent": "arithmetic-height-geometry/1.2.0"})
        try:
            with urlopen(request, timeout=self.timeout) as response:
                data = response.read(_MAX + 1)
        except HTTPError as exc:
            exc.close()
            raise APIError(f"AHG API returned HTTP {exc.code}", status=exc.code) from exc
        except (URLError, OSError, HTTPException) as exc:
            raise APIError("Could not reach the AHG API") from exc
        if len(data) > _MAX:
            raise APIError("AHG API response exceeds 8 MiB")
        try:
            result = json.loads(data.decode("utf-8-sig"))
        except (ValueError, RecursionError) as exc:
            raise APIError("AHG API returned invalid JSON") from exc
        if not isinstance(result, dict):
            raise APIError("Expected a JSON object from the AHG API")
        return result

    def questions(self, q="", limit=10):
        """Search by keyword. Return an object with count and records."""
        if not isinstance(q, str):
            raise ValueError("q must be a string")
        data = self._get("questions", q=q, limit=_positive(limit, "limit"))
        if (type(data.get("count")) is not int or data["count"] < 0
                or not isinstance(data.get("records"), list)):
            raise APIError("Expected question count and records")
        return data

    def question(self, record_id):
        """Fetch one question by the identifier returned by questions()."""
        return self._get("questions/" + _identifier(record_id))

    def paper(self, record_id, page=1):
        """Request page 1 or another positive page number of a paper."""
        return self._get("papers/" + _identifier(record_id), page=_positive(page, "page"))

    def theorem(self, record_id):
        """Retrieve an online theorem record, e.g. client.theorem('AHG-03')."""
        return self._get("theorems/" + _identifier(record_id))
