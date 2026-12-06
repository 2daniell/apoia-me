from accounts.service import create_account
from organizations.models import Organization


def create_organization(name, password, email):

    if len(name) < 3:
        raise ValueError("O nome da organização é muito curto")

    account = create_account(email=email, password=password)

    organization = Organization.objects.create(account=account, name=name)

    return organization
