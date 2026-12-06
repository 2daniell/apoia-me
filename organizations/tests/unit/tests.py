from unittest.mock import MagicMock, patch

from django.test import SimpleTestCase

from organizations.service import create_organization


class OrganizationUnitTests(SimpleTestCase):
    @patch("organizations.service.create_account")
    @patch("organizations.service.Organization.objects.create")
    def test_create_organization(self, mock_organization, mock_account):

        account = MagicMock()
        organization = MagicMock()

        mock_organization.return_value = organization
        mock_account.return_value = account

        result = create_organization(
            name="ONS", password="12345678", email="ons@email.com"
        )

        mock_account.assert_called_once_with(email="ons@email.com", password="12345678")

        mock_organization.assert_called_once_with(account=account, name="ONS")

        self.assertEqual(result, organization)

    @patch("organizations.service.create_account")
    @patch("organizations.service.Organization.objects.create")
    def test_create_with_invalid_password(self, mock_organization, mock_account):

        mock_account.side_effect = ValueError("A senha é muito curta")

        with self.assertRaisesMessage(ValueError, "A senha é muito curta"):
            create_organization(name="ONS", password="123", email="ons@email.com")

        mock_organization.assert_not_called()

    @patch("organizations.service.create_account")
    @patch("organizations.service.Organization.objects.create")
    def test_create_with_invalid_name(self, mock_organization, mock_account):

        with self.assertRaisesMessage(
            ValueError, "O nome da organização é muito curto"
        ):
            create_organization(name="AB", password="12345678", email="ons@email.com")

        mock_account.assert_not_called()
        mock_organization.assert_not_called()
