from decimal import Decimal
from django.db import models
from django.db.models import Q

from apps.accounting.models.currency import Currency
from apps.customers.models import Customer
from common import BaseModel


class CustomerCreditLimit(BaseModel):
    partner = models.ForeignKey(
        Customer,
        on_delete=models.CASCADE,
        related_name="credit_limits",
    )
    credit_limit = models.DecimalField(max_digits=14, decimal_places=2)
    currency = models.ForeignKey(Currency, on_delete=models.PROTECT)

    active = models.BooleanField(default=True)
    note = models.TextField(blank=True)

    total_due = models.DecimalField(max_digits=14, decimal_places=2, default=Decimal("0.00"))
    remaining_credit = models.DecimalField(max_digits=14, decimal_places=2, default=Decimal("0.00"))


    class Meta:
        db_table = "customer_credit_limit"
        constraints = [
            # 1 customer uchun faqat 1 ta active limit
            models.UniqueConstraint(
                fields=["partner"],
                condition=Q(active=True),
                name="unique_active_credit_limit_per_partner",
            )
        ]

    def __str__(self):
        return f"{self.partner} - {self.credit_limit} {self.currency.code}"