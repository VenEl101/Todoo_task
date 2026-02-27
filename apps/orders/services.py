from django.db import transaction
from rest_framework.exceptions import ValidationError

from apps.approvals.services import ApprovalService
from apps.credit.models import CustomerCreditLimit
from apps.credit.services import CreditLimitService
from apps.orders.models import Status


class OrderService:
    @staticmethod
    @transaction.atomic
    def confirm(order, requested_by):
        """
        Task confirm oqimi:
        1) approval check (agar >10000 bo'lsa)
        2) credit limit check
        3) order -> confirmed
        """
        if order.status != Status.DRAFT:
            raise ValidationError("Faqat draft order confirm qilinadi.")

        # 1) approval gate
        ApprovalService.ensure_can_confirm(order, requested_by)

        # 2) credit limit check
        credit = (
            CustomerCreditLimit.objects
            .select_for_update()
            .filter(partner=order.customer, currency=order.currency, active=True)
            .first()
        )

        if credit:
            CreditLimitService.recalculate_credit(credit)

            projected = credit.total_due + order.amount_total
            if projected > credit.credit_limit:
                raise ValidationError(
                    {
                        "detail": "Credit limitdan oshib ketdi. Order confirm bo'lmadi.",
                        "credit_limit": str(credit.credit_limit),
                        "total_due": str(credit.total_due),
                        "order_amount": str(order.amount_total),
                        "projected_total": str(projected),
                        "remaining_credit": str(credit.remaining_credit),
                    }
                )

        # 3) confirm
        order.status = Status.CONFIRMED
        order.save(update_fields=["status"])
        return order