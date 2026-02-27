from decimal import Decimal
from django.db import transaction
from rest_framework.exceptions import ValidationError

from apps.accounting.models.invoice import Invoice
from apps.approvals.models import SaleApprovalRequest, State

APPROVAL_THRESHOLD = Decimal("10000.00")


class ApprovalService:
    @staticmethod
    def needs_approval(order) -> bool:
        # task: 10000$ dan katta bo'lsa approval
        return order.amount_total > APPROVAL_THRESHOLD

    @staticmethod
    @transaction.atomic
    def get_or_create_request(order, requested_by):
        """
        Order katta bo'lsa approval request yaratadi (submitted).
        """
        if not ApprovalService.needs_approval(order):
            return None

        approval, created = SaleApprovalRequest.objects.get_or_create(
            sale_order=order,
            defaults={
                "requested_by": requested_by,
                "state": State.SUBMITTED,
            },
        )

        # Agar oldin yaratilgan bo'lsa, state'ni o'zgartirmaymiz (taskda shart emas)
        if created:
            return approval

        return approval

    @staticmethod
    def ensure_can_confirm(order, requested_by):
        """
        Confirmdan oldin approval kerak bo'lsa, approved bo'lishi shart.
        approved bo'lmasa ValidationError.
        """
        if not ApprovalService.needs_approval(order):
            return None

        approval = ApprovalService.get_or_create_request(order, requested_by)

        if approval.state != State.APPROVED:
            raise ValidationError(
                {
                    "detail": "Order 10000 dan katta. Avval Sales Manager approval qilishi kerak.",
                    "approval_id": str(approval.id),
                    "approval_state": approval.state,
                }
            )

        return approval

    @staticmethod
    @transaction.atomic
    def approve(approval: SaleApprovalRequest, approved_by):
        # 1) approval state update
        approval.state = State.APPROVED
        approval.approved_by = approved_by
        approval.reject_reason = ""
        approval.save(update_fields=["state", "approved_by", "reject_reason"])

        order = approval.sale_order

        # 2) order auto-confirm (senda qanday bo‘lsa o‘sha statusga o‘tkaz)
        # masalan:
        order.status = "confirmed"
        order.save(update_fields=["status"])

        # 3) invoice auto-create (bitta orderga bitta invoice)
        Invoice.objects.get_or_create(
            defaults={
                "customer": order.customer,
                "currency": order.currency,
                "total_amount": order.amount_total,
                "due_amount": order.amount_total,
                "status": "draft",  # yoki "draft"
                "payment_status": "unpaid",
            },
        )

    @staticmethod
    @transaction.atomic
    def reject(approval: SaleApprovalRequest, approved_by, reason: str):
        if not reason:
            raise ValidationError({"reject_reason": "Reject sababi majburiy."})

        if approval.state not in [State.SUBMITTED, State.DRAFT]:
            raise ValidationError("Bu approval'ni reject qilib bo'lmaydi.")

        approval.state = State.REJECTED
        approval.approved_by = approved_by
        approval.reject_reason = reason
        approval.save(update_fields=["state", "approved_by", "reject_reason"])

        return approval