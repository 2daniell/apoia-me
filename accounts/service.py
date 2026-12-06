from django.core.exceptions import ValidationError
from django.core.validators import validate_email

from accounts.models import Account


def create_account(email, password):

    try:
        validate_email(email)
    except ValidationError:
        raise ValueError("Email invalido") from None

    if len(password) < 8:
        raise ValueError("A senha é muito curta")

    exists = Account.objects.filter(email=email).exists()

    if exists:
        raise ValueError("Email já cadastrado")

    account = Account.objects.create_account(email=email, password=password)

    return account
