"""Test real HTTP behavior with mocked cloud responses; no API charges."""
import http.client
import json
import threading
import unittest
from http.server import HTTPServer
from unittest.mock import patch
from raspi_research.server import Handler


class TestApi(unittest.TestCase):
    def setUp(self):
        self.server = HTTPServer(("127.0.0.1", 0), Handler)
        self.server.access_token = "t" * 32
        self.thread = threading.Thread(target=self.server.serve_forever, daemon=True)
        self.thread.start()

    def tearDown(self):
        self.server.shutdown()
        self.server.server_close()
        self.thread.join(timeout=2)

    def send(self, method, path, body=None, auth=True):
        headers = {"Content-Type": "application/json"}
        if auth:
            headers["Authorization"] = "Bearer " + "t" * 32
        connection = http.client.HTTPConnection(
            "127.0.0.1", self.server.server_address[1], timeout=2)
        connection.request(method, path, body=body, headers=headers)
        response = connection.getresponse()
        output = response.status, json.loads(response.read())
        connection.close()
        return output

    def test_health(self):
        status, payload = self.send("GET", "/health", auth=False)
        self.assertEqual(status, 200)
        self.assertEqual(payload["inference"], "cloud")

    def test_auth_required(self):
        status, _ = self.send("POST", "/v1/chat", "{}", auth=False)
        self.assertEqual(status, 401)

    def test_answer(self):
        with patch("raspi_research.server.ask",
                   return_value={"answer": "Xin chào", "model": "test"}) as mock:
            status, result = self.send("POST", "/v1/chat",
                                       json.dumps({"question": "Chào"}))
        self.assertEqual(status, 200)
        self.assertEqual(result["answer"], "Xin chào")
        mock.assert_called_once_with("Chào")

    def test_missing_question(self):
        status, _ = self.send("POST", "/v1/chat", '{"other":"x"}')
        self.assertEqual(status, 400)

    def test_large_body(self):
        status, _ = self.send("POST", "/v1/chat", "x" * 9000)
        self.assertEqual(status, 413)

    def test_safe_cloud_failure(self):
        with patch("raspi_research.server.ask", side_effect=RuntimeError("secret")):
            status, payload = self.send(
                "POST", "/v1/chat", json.dumps({"question": "Hello"}))
        self.assertEqual(status, 502)
        self.assertNotIn("secret", payload["error"])
