from django.test import SimpleTestCase
from django.urls import reverse


class AccountIntegrationTest(SimpleTestCase):
    def test_get_template(self):
        response = self.client.get(reverse("login"))
        self.assertTemplateUsed(response, "pages/login.html")
