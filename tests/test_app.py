"""Tests for the public deanery and application pages."""

import unittest

from fastapi.testclient import TestClient

from app import app
import config


class PublicPageTests(unittest.TestCase):
    """Check that the public pages use the configured deaneries and parishes."""

    def setUp(self):
        """Create a test client for requests to the FastAPI application."""
        self.client = TestClient(app)

    def test_home_lists_configured_deaneries(self):
        """Show every configured deanery on the home page."""
        response = self.client.get("/")

        self.assertEqual(response.status_code, 200)
        for deanery in config.DEANERIES.values():
            self.assertIn(deanery["name"], response.text)

    def test_live_deanery_shows_application_fields_and_parishes(self):
        """Show the application form and configured parish options."""
        live_slug, live_deanery = next(
            (slug, details)
            for slug, details in config.DEANERIES.items()
            if details["live"]
        )

        response = self.client.get(f"/deaneries/{live_slug}")

        self.assertEqual(response.status_code, 200)
        self.assertIn(live_deanery["name"], response.text)
        for parish in config.PARISHES:
            self.assertIn(parish["name"], response.text)
        self.assertIn('name="year_joined"', response.text)
        self.assertNotIn('name="date_of_birth"', response.text)

    def test_unavailable_deanery_does_not_show_application_form(self):
        """Explain that a configured but closed deanery is not open yet."""
        closed_slug, closed_deanery = next(
            (slug, details)
            for slug, details in config.DEANERIES.items()
            if not details["live"]
        )

        response = self.client.get(f"/deaneries/{closed_slug}")

        self.assertEqual(response.status_code, 200)
        self.assertIn(closed_deanery["name"], response.text)
        self.assertIn("not available yet", response.text)
        self.assertNotIn('name="full_name"', response.text)

    def test_unknown_deanery_returns_not_found(self):
        """Return a not-found response for an unconfigured deanery."""
        response = self.client.get("/deaneries/not-configured")

        self.assertEqual(response.status_code, 404)

    def test_static_stylesheet_is_available(self):
        """Serve the mobile-first stylesheet from the static route."""
        response = self.client.get("/static/site.css")

        self.assertEqual(response.status_code, 200)
        self.assertIn("--color-red", response.text)


if __name__ == "__main__":
    unittest.main()
