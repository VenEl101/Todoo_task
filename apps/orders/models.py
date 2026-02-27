from django.db import models

from apps.accounting.models.currency import Currency
from common import BaseModel


class Status(models.TextChoices):
    DRAFT = "draft", "Draft"
    CONFIRMED = "confirmed", "Confirmed"
    CANCELLED = "cancelled", "Cancelled"


class Order(BaseModel):

    customer = models.ForeignKey(
        "customers.Customer",
        on_delete=models.PROTECT,
        related_name="orders",
    )
    currency = models.ForeignKey(Currency, on_delete=models.PROTECT)

    amount_total = models.DecimalField(max_digits=14, decimal_places=2)
    status = models.CharField(max_length=20, choices=Status, default="draft")


    class Meta:
        db_table = "orders"

    def __str__(self):
        return f"SO-{self.id}"