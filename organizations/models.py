from django.db import models

from accounts.models import Account


class Organization(models.Model):
    class Status(models.TextChoices):
        PENDING = "PENDENTE"
        APPROVED = "APROVADO"
        REJECTED = "REJEITADO"

    account = models.OneToOneField(
        Account, on_delete=models.CASCADE, related_name="organization"
    )

    name = models.CharField(max_length=255)

    status = models.CharField(
        max_length=20, choices=Status.choices, default=Status.PENDING
    )

    created_at = models.DateTimeField(auto_now_add=True)
    approved_at = models.DateTimeField(null=True, blank=True)
