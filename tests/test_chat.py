import json
import unittest
from unittest.mock import patch
from raspi_research.cloud import ask

class FakeResponse:
    def __enter__(self):
        return self
    def __exit__(self, *args):
        return False
    def read(self, *args):
        return json.dumps({"model": "test-model",
                           "choices": [{"message": {"content": "42"}}]}).encode()

class TestCloud(unittest.TestCase):
    def test_uses_cloud_and_returns_answer(self):
        with patch("raspi_research.cloud.urlopen", return_value=FakeResponse()) as mocked:
            output = ask("What is the answer?", api_key="dummy-test-key")
        self.assertEqual(output["answer"], "42")
        self.assertEqual(mocked.call_args.kwargs["timeout"], 30)
        self.assertEqual(mocked.call_args.args[0].full_url,
                         "https://api.openai.com/v1/chat/completions")

    def test_empty_prompt_rejected(self):
        with self.assertRaises(ValueError):
            ask(" ", api_key="dummy-test-key")

    def test_oversized_prompt_rejected(self):
        with self.assertRaises(ValueError):
            ask("x" * 4001, api_key="dummy-test-key")

    def test_missing_api_key(self):
        with patch.dict("os.environ", {}, clear=True):
            with self.assertRaises(RuntimeError):
                ask("Hello")
