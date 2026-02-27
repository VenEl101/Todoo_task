from django.db import models

from apps.accounting.models.currency import Currency
from common import BaseModel


class Status(models.TextChoices):
    DRAFT = "draft", "Draft"
    POSTED = "posted", "Posted"
    CANCELLED = "cancelled", "Cancelled"


class PaymentStatus(models.TextChoices):
    UNPAID = "unpaid", "Unpaid"
    PARTIAL = "partial", "Partial"
    PAID = "paid", "Paid"



class Invoice(BaseModel):

    customer = models.ForeignKey(
        "customers.Customer",
        on_delete=models.PROTECT,
        related_name="invoices",
    )
    currency = models.ForeignKey(Currency, on_delete=models.PROTECT)

    total_amount = models.DecimalField(max_digits=14, decimal_places=2)
    due_amount = models.DecimalField(max_digits=14, decimal_places=2)

    status = models.CharField(max_length=20, choices=Status, default="draft")
    payment_status = models.CharField(max_length=20, choices=PaymentStatus, default="unpaid")

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "accounting_invoice"

    def __str__(self):
        return f"INV-{self.id}"