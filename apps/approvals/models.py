from django.conf import settings
from django.db import models

from apps.orders.models import Order
from common import BaseModel


class State(models.TextChoices):
    DRAFT = "draft", "Draft"
    SUBMITTED = "submitted", "Submitted"
    APPROVED = "approved", "Approved"
    REJECTED = "rejected", "Rejected"



class SaleApprovalRequest(BaseModel):


    name = models.CharField(max_length=50, unique=True, blank=True)

    sale_order = models.OneToOneField(
        Order,
        on_delete=models.CASCADE,
        related_name="approval_request",
    )

    requested_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        related_name="approval_requests",
    )
    approved_by = models.ForeignKey(
        settings.AUTH_USER_MODEL,
        on_delete=models.PROTECT,
        null=True, blank=True,
        related_name="approval_actions",
    )

    state = models.CharField(max_length=20, choices=State, default="draft")
    total_amount = models.DecimalField(max_digits=14, decimal_places=2, default=0)
    reject_reason = models.TextField(blank=True)

    created_at = models.DateTimeField(auto_now_add=True)

    class Meta:
        db_table = "approvals_sales"

    def save(self, *args, **kwargs):
        if not self.name:
            self.name = f"SAR-{SaleApprovalRequest.objects.count() + 1:05d}"


        if self.sale_order:
            self.total_amount = self.sale_order.amount_total

        super().save(*args, **kwargs)

    def __str__(self):
        return self.name