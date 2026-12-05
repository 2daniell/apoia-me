from django.test import TestCase
from django.urls import reverse


class HomeViewTest(TestCase):
    def test_home_status_code(self):
        response = self.client.get(reverse("home"))
        self.assertEqual(response.status_code, 200)

    def test_home_template(self):
        response = self.client.get(reverse("home"))
        self.assertTemplateUsed(response, "pages/home.html")

    def test_with_wrong_method(self):
        response = self.client.post(reverse("home"))
        self.assertEqual(response.status_code, 405)
