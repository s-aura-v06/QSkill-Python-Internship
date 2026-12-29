"""API-independent regression tests for Aura AI Studio."""
import io
import unittest
from unittest.mock import patch

from app import create_app
from app.routes import get_file_size, extract_document
from werkzeug.datastructures import FileStorage


class AuraTests(unittest.TestCase):
    def setUp(self):
        self.app = create_app({
            "TESTING": True,
            "GEMINI_API_KEY": "test-key",
            "MAX_CONTENT_LENGTH": 3 * 1024 * 1024,
            "MAX_FILES": 20,
            "MAX_FILE_SIZE": 1024 * 1024,
            "MAX_TOTAL_SIZE": 2 * 1024 * 1024,
        })
        self.client = self.app.test_client()

    def upload(self, name, content):
        return (io.BytesIO(content), name)

    def test_pages_and_security_headers(self):
        for path in ("/", "/chat", "/about", "/contact"):
            response = self.client.get(path)
            self.assertEqual(response.status_code, 200, path)
            self.assertEqual(response.headers.get("X-Content-Type-Options"), "nosniff")
            self.assertEqual(response.headers.get("X-Frame-Options"), "DENY")

    def test_empty_message_rejected(self):
        response = self.client.post("/api/chat", data={})
        self.assertEqual(response.status_code, 400)

    def test_empty_file_rejected_before_gemini(self):
        response = self.client.post("/api/chat", data={"files": [self.upload("empty.txt", b"")]}, content_type="multipart/form-data")
        self.assertEqual(response.status_code, 400)
        self.assertIn("empty", response.get_json()["error"].lower())

    def test_unsupported_extension_rejected(self):
        response = self.client.post("/api/chat", data={"files": [self.upload("payload.exe", b"abc")]}, content_type="multipart/form-data")
        self.assertEqual(response.status_code, 400)

    def test_single_file_size_limit(self):
        response = self.client.post("/api/chat", data={"files": [self.upload("large.txt", b"x" * (1024 * 1024 + 1))]}, content_type="multipart/form-data")
        self.assertEqual(response.status_code, 400)
        self.assertIn("1 MB", response.get_json()["error"])

    def test_total_size_limit(self):
        # Test config uses a 2 MiB total cap; three files are each under 1 MiB.
        data = {"files": [self.upload("a.txt", b"a" * 800_000), self.upload("b.txt", b"b" * 800_000), self.upload("c.txt", b"c" * 800_000)]}
        response = self.client.post("/api/chat", data=data, content_type="multipart/form-data")
        self.assertEqual(response.status_code, 400)
        self.assertIn("250 MB", response.get_json()["error"])

    def test_more_than_twenty_files_rejected(self):
        data = {"files": [self.upload(f"f{i}.txt", b"ok") for i in range(21)]}
        response = self.client.post("/api/chat", data=data, content_type="multipart/form-data")
        self.assertEqual(response.status_code, 400)
        self.assertIn("20", response.get_json()["error"])

    def test_attachment_only_submission(self):
        with patch("app.routes.generate_multimodal_response", return_value="Mocked document summary") as mocked:
            response = self.client.post("/api/chat", data={"files": [self.upload("notes.txt", b"Hello Aura") ]}, content_type="multipart/form-data")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.get_json()["reply"], "Mocked document summary")
        self.assertTrue(mocked.called)

    def test_valid_text_file_extraction(self):
        file = FileStorage(stream=io.BytesIO(b"Aura document"), filename="notes.txt")
        with self.app.app_context():
            name, content = extract_document(file)
        self.assertEqual(name, "notes.txt")
        self.assertIn("Aura document", content)

    def test_upload_size_helper_empty_and_nonempty(self):
        empty = FileStorage(stream=io.BytesIO(b""), filename="empty.txt")
        with self.assertRaises(ValueError):
            with self.app.app_context():
                get_file_size(empty)
        good = FileStorage(stream=io.BytesIO(b"x"), filename="one.txt")
        with self.app.app_context():
            self.assertEqual(get_file_size(good), 1)

    def test_filename_path_is_not_used_as_storage_path(self):
        file = FileStorage(stream=io.BytesIO(b"safe"), filename="../../../../private.txt")
        with self.app.app_context():
            from app.routes import get_extension
            self.assertEqual(get_extension(file), "txt")

    def test_production_debug_default_is_off(self):
        from config import Config
        self.assertFalse(Config.DEBUG)

    def test_chat_template_has_attachment_controls(self):
        response = self.client.get("/chat")
        body = response.get_data(as_text=True)
        self.assertIn("attachmentPreview", body)
        self.assertIn("uploadStatus", body)
        self.assertIn(".webp", body)
        self.assertNotIn('aria-label="Write your message" required', body)


if __name__ == "__main__":
    unittest.main(verbosity=2)
