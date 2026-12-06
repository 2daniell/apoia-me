from django.test import TestCase

from accounts.models import Account
from organizations.models import Organization


class OrganizationModelTest(TestCase):
    def test_create_organization(self):

        self.account = Account.objects.create_account(
            email="organization@example.com",
            password="testing123",
        )

        organization = Organization.objects.create(
            account=self.account,
            name="Minha Organização",
        )

        self.assertEqual(organization.name, "Minha Organização")
        self.assertEqual(organization.account, self.account)
