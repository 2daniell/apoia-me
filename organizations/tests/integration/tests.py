from django.test import TestCase
from django.urls import reverse

from accounts.models import Account
from organizations.models import Organization


class OrganizationIntegrationTest(TestCase):
    def test_create_organization(self):

        response = self.client.post(
            reverse("register"),
            {
                "name": "Organização Mundial da Saude",
                "email": "empresa@email.com",
                "password": "12345678",
            },
        )

        self.assertEqual(response.status_code, 302)
        self.assertEqual(Organization.objects.count(), 1)

        organization = Organization.objects.first()
        self.assertEqual(organization.name, "Organização Mundial da Saude")
        self.assertEqual(organization.account.email, "empresa@email.com")
        self.assertTrue(organization.account.check_password("12345678"))
        self.assertNotEqual(organization.account.password, "12345678")

    def test_create_organization_with_invalid_password(self):
        response = self.client.post(
            reverse("register"),
            {
                "name": "Organização Mundial da Saúde",
                "email": "empresa@email.com",
                "password": "1234567",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "pages/register.html")
        self.assertEqual(Organization.objects.count(), 0)
        self.assertEqual(Account.objects.count(), 0)
        self.assertTrue(response.context["form"].has_error("password"))

    def test_create_organization_with_invalid_email(self):
        response = self.client.post(
            reverse("register"),
            {
                "name": "Organização Mundial da Saúde",
                "email": "email-invalido",
                "password": "12345678",
            },
        )

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "pages/register.html")
        self.assertEqual(Organization.objects.count(), 0)
        self.assertEqual(Account.objects.count(), 0)
        self.assertTrue(response.context["form"].has_error("email"))

    def test_create_organization_with_invalid_name(self):
        response = self.client.post(
            reverse("register"),
            {"name": "ON", "email": "empresa@email.com", "password": "12345678"},
        )

        self.assertEqual(response.status_code, 200)
        self.assertTemplateUsed(response, "pages/register.html")
        self.assertEqual(Organization.objects.count(), 0)
        self.assertEqual(Account.objects.count(), 0)
        self.assertTrue(response.context["form"].has_error("name"))

    def test_get_register_page(self):
        response = self.client.get(reverse("register"))
        self.assertTemplateUsed(response, "pages/register.html")
