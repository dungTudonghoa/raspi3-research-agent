import base64
import tempfile
import unittest
from pathlib import Path
from tools.research_preparation.intake import pdf, manifest
from tools.research_preparation.storage import list_all
from tools.research_preparation.youtube import parse_video, vtt_to_md

class TestVideo(unittest.TestCase):
    def test_youtube_id(self):
        self.assertEqual(parse_video("https://youtu.be/dQw4w9WgXcQ"), "dQw4w9WgXcQ")

    def test_ssrf_block(self):
        for url in ["http://127.0.0.1/watch?v=dQw4w9WgXcQ",
                    "https://evil.com/watch?v=dQw4w9WgXcQ",
                    "https://youtube.com.evil.test/watch?v=dQw4w9WgXcQ"]:
            with self.subTest(url=url), self.assertRaises(ValueError):
                parse_video(url)

    def test_timestamps(self):
        input_text = "WEBVTT\n\n00:00:01.000 --> 00:00:02.000\nHello\n"
        self.assertIn("[00:00:01.000] Hello", vtt_to_md(input_text, "https://youtube.com"))

class TestPdf(unittest.TestCase):
    def test_pdf_and_manifest(self):
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            item = pdf(root, "report.pdf", base64.b64encode(b"%PDF-1.4\n").decode())
            self.assertEqual(len(list_all(root)), 1)
            result = manifest(root, [item["id"]])
            self.assertEqual(result["status"], "requires_human_review")
            self.assertEqual(result["sources"][0]["kind"], "pdf")

    def test_reject_non_pdf(self):
        with tempfile.TemporaryDirectory() as tmp, self.assertRaises(ValueError):
            pdf(Path(tmp), "a.pdf", base64.b64encode(b"not a pdf").decode())

if __name__ == "__main__":
    unittest.main()
