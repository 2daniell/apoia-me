from unittest import TestCase
from unittest.mock import MagicMock, patch

from accounts.service import create_account


class CreateAccountTest(TestCase):
    @patch("accounts.service.Account.objects")
    def test_create_account(self, mock_account):

        account = MagicMock()

        mock_account.filter.return_value.exists.return_value = False
        mock_account.create_account.return_value = account

        result = create_account(email="usuario@email.com", password="12345678")

        mock_account.filter.assert_called_once_with(email="usuario@email.com")

        mock_account.filter.return_value.exists.assert_called_once()

        mock_account.create_account.assert_called_once_with(
            email="usuario@email.com", password="12345678"
        )

        self.assertEqual(result, account)

    @patch("accounts.service.Account.objects")
    def test_create_account_with_invalid_email(self, mock_account):

        with self.assertRaisesRegex(ValueError, "Email invalido"):
            create_account(email="email-invalido", password="12345678")

        mock_account.filter.assert_not_called()
        mock_account.create_account.assert_not_called()

    @patch("accounts.service.Account.objects")
    def test_create_account_with_short_password(self, mock_account):

        with self.assertRaisesRegex(ValueError, "A senha é muito curta"):
            create_account(email="usuario@email.com", password="1234567")

        mock_account.filter.assert_not_called()
        mock_account.create_account.assert_not_called()

    @patch("accounts.service.Account.objects")
    def test_create_account_with_existing_email(self, mock_account):

        mock_account.filter.return_value.exists.return_value = True

        with self.assertRaisesRegex(ValueError, "Email já cadastrado"):
            create_account(email="usuario@email.com", password="12345678")

        mock_account.create_account.assert_not_called()

    @patch("accounts.service.Account.objects")
    def test_create_account_with_password_of_exactly_8_characters(self, mock_account):

        account = MagicMock()

        mock_account.filter.return_value.exists.return_value = False
        mock_account.create_account.return_value = account

        result = create_account(email="usuario@email.com", password="12345678")

        self.assertEqual(result, account)

        mock_account.create_account.assert_called_once_with(
            email="usuario@email.com", password="12345678"
        )

    @patch("accounts.service.Account.objects")
    def test_create_account_when_email_does_not_exist(self, mock_account):

        account = MagicMock()

        mock_account.filter.return_value.exists.return_value = False
        mock_account.create_account.return_value = account

        result = create_account(email="novo@email.com", password="12345678")

        self.assertEqual(result, account)
        mock_account.create_account.assert_called_once()
