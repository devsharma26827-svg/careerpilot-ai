from django.test import SimpleTestCase
from django.conf import settings
from django.urls import reverse, resolve

class PlaceholderConfigurationTest(SimpleTestCase):
    def test_settings_loaded(self):
        """Verify that the Django settings module has been loaded successfully."""
        self.assertIsNotNone(settings.SECRET_KEY)
        self.assertTrue(len(settings.SECRET_KEY) > 0)

    def test_dependencies_importable(self):
        """Verify that primary dependencies are installed and importable."""
        try:
            import google.genai
            import PyPDF2
            import fpdf
            import pandas
            import plotly
        except ImportError as e:
            self.fail(f"Failed to import a critical dependency: {e}")

    def test_admin_url_routing(self):
        """Verify that the admin route is mapped and resolves correctly."""
        resolver = resolve('/admin/')
        self.assertEqual(resolver.view_name, 'admin:index')
