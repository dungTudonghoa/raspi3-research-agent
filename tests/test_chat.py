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
        return json.dumps({
            "model": "demo",
            "choices": [{"message": {"content": "42"}}],
        }).encode()


class TestCloud(unittest.TestCase):
    def test_groq_endpoint_and_answer(self):
        with patch("raspi_research.cloud.urlopen", return_value=FakeResponse()) as urlopen:
            answer = ask("What is the answer?", api_key="dummy-test-key")
        request = urlopen.call_args.args[0]
        self.assertEqual(answer["answer"], "42")
        self.assertEqual(
            request.full_url, "https://api.groq.com/openai/v1/chat/completions")
        self.assertEqual(json.loads(request.data)["model"], "openai/gpt-oss-20b")
        self.assertEqual(urlopen.call_args.kwargs["timeout"], 30)
        self.assertEqual(request.get_header("User-agent"),
                         "raspi-research-agent/0.2")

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

    def test_placeholder_api_key_rejected(self):
        with self.assertRaises(RuntimeError):
            ask("Hello", api_key="REPLACE_WITH_GROQ_API_KEY")
