"""Basic route tests for the bilingual chatbot (stdlib unittest, no Ollama needed)."""

import unittest

import app as flask_app


class AppRoutesTests(unittest.TestCase):
    def setUp(self):
        flask_app.app.config.update(TESTING=True)
        self.client = flask_app.app.test_client()

    def test_root_redirects_to_default_language(self):
        response = self.client.get("/")
        self.assertEqual(response.status_code, 302)
        self.assertIn("/en/", response.headers.get("Location", ""))

    def test_english_and_spanish_home_pages_render(self):
        for lang in ("en", "es"):
            response = self.client.get(f"/{lang}/")
            self.assertEqual(response.status_code, 200, msg=f"/{lang}/ failed")
            self.assertIn(b"<!DOCTYPE html>", response.data.upper().replace(b"<!doctype html>", b"<!DOCTYPE html>"))

    def test_chat_pages_render(self):
        for lang in ("en", "es"):
            response = self.client.get(f"/{lang}/chat")
            self.assertEqual(response.status_code, 200, msg=f"/{lang}/chat failed")

    def test_unsupported_language_returns_404(self):
        response = self.client.get("/fr/")
        self.assertEqual(response.status_code, 404)


if __name__ == "__main__":
    unittest.main()
