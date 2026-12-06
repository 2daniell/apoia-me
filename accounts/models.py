from django.contrib.auth.models import AbstractBaseUser, BaseUserManager
from django.db import models


class AccountManager(BaseUserManager):
    def create_account(self, email, password, **extra_fields):

        if not email:
            raise ValueError("Email é obrigatorio")

        if not password:
            raise ValueError("Senha é obrigatoria")

        email = self.normalize_email(email)
        account = self.model(email=email, **extra_fields)
        account.set_password(password)
        account.save(using=self._db)
        return account

    def create_admin_account(self, email, password):

        return self.create_account(email, password, is_admin=True)


class Account(AbstractBaseUser):
    email = models.EmailField(unique=True)
    is_admin = models.BooleanField(default=False)
    is_active = models.BooleanField(default=False)
    created_at = models.DateTimeField(auto_now_add=True)
    objects = AccountManager()
    USERNAME_FIELD = "email"
