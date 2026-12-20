"""Offline transport tests. Never send user queries to the public service."""
import io
import json
import unittest
from unittest.mock import patch
from urllib.error import HTTPError, URLError
from urllib.parse import parse_qs, urlsplit

from ahg import Client, APIError


class ClientTests(unittest.TestCase):
    def setUp(self):
        stub = patch("ahg.client.urlopen")
        self.open = stub.start()
        self.addCleanup(stub.stop)
        self.client = Client(timeout=3.5)

    def reply(self, obj):
        self.open.return_value = io.BytesIO(json.dumps(obj, ensure_ascii=False).encode("utf-8"))

    def check(self, path, **params):
        request = self.open.call_args.args[0]
        parts = urlsplit(request.full_url)
        self.assertEqual(request.get_method(), "GET")
        self.assertEqual(request.get_header("Accept"), "application/json")
        self.assertEqual(parts.scheme, "https")
        self.assertEqual(parts.netloc, "arithmetic-height-geometry.tendersundae16.chatgpt.site")
        self.assertEqual(parts.path, "/api/v1/" + path)
        self.assertEqual(parse_qs(parts.query, keep_blank_values=True),
                         {k: [str(v)] for k, v in params.items()})
        self.assertEqual(self.open.call_args.kwargs, {"timeout": 3.5})

    def test_search(self):
        q = "高度 & π +?/测"
        sample = {"count": 1, "records": [{"id": "Q-3", "title": "高度"}]}
        self.reply(sample)
        self.assertEqual(self.client.questions(q, limit=4), sample)
        self.check("questions", q=q, limit=4)

    def test_default_search(self):
        self.reply({"count": 0, "records": []})
        self.assertFalse(self.client.questions()["records"])
        self.check("questions", q="", limit=10)

    def test_details(self):
        for route, method, key, options in [
            ("questions", self.client.question, "Q-3", {}),
            ("theorems", self.client.theorem, "AHG-03", {}),
            ("papers", self.client.paper, "PI-02", {"page": 4}),
        ]:
            self.reply({"id": key})
            self.assertEqual(method(key, **options), {"id": key})
            self.check(route + "/" + key, **options)

    def test_input_rejected_before_request(self):
        for bad in [True, float("inf"), "3", 0, -2, None, float("nan")]:
            with self.assertRaises(ValueError):
                Client(timeout=bad)
            with self.assertRaises(ValueError):
                self.client.questions("rank", limit=bad)
            with self.assertRaises(ValueError):
                self.client.paper("PI-02", page=bad)
        for bad in ["", "https://example.org", "../a", "..", "x?q=0", "/", 0, None]:
            with self.assertRaises(ValueError):
                self.client.question(bad)
        self.open.assert_not_called()

    def test_network_errors(self):
        self.open.side_effect = HTTPError("unused", 404, "not found", {}, None)
        with self.assertRaises(APIError) as catch:
            self.client.question("missing")
        self.assertEqual(catch.exception.status, 404)
        for failure in [URLError("offline"), TimeoutError("timeout")]:
            self.open.side_effect = failure
            with self.assertRaises(APIError) as catch:
                self.client.theorem("AHG-01")
            self.assertIsNone(catch.exception.status)

    def test_bad_response(self):
        for payload in [b"<html>", b"[]", b"{", b'{"count":1,"records":{}}', b"{}"]:
            self.open.return_value = io.BytesIO(payload)
            with self.assertRaises(APIError):
                self.client.questions()
        with patch("ahg.client._MAX", 2):
            self.reply({"long": "response"})
            with self.assertRaisesRegex(APIError, "exceeds"):
                self.client.paper("PI-02")
