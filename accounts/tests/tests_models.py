from django.test import TestCase

from accounts.models import Account


class AccountManagerTests(TestCase):
    def test_create_organization_account(self):
        account: Account = Account.objects.create_account(
            email="test@testing.com", password="testing123"
        )
        self.assertEqual(account.email, "test@testing.com")
        self.assertTrue(account.check_password("testing123"))
        self.assertFalse(account.is_admin)

    def test_create_account_without_email(self):
        with self.assertRaisesMessage(ValueError, "Email é obrigatorio"):
            Account.objects.create_account(
                email="",
                password="testing123",
            )

    def test_create_account_without_password(self):
        with self.assertRaisesMessage(ValueError, "Senha é obrigatoria"):
            Account.objects.create_account(
                email="daniel@example.com",
                password="",
            )

    def test_create_admin_account(self):
        account: Account = Account.objects.create_admin_account(
            email="admin@testing.com", password="testing123"
        )
        self.assertEqual(account.email, "admin@testing.com")
        self.assertTrue(account.check_password("testing123"))
        self.assertTrue(account.is_admin)
