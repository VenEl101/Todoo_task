from decimal import Decimal

from django.db import transaction
from django.db.models import Sum

from apps.accounting.models.invoice import Invoice, PaymentStatus, Status
from apps.credit.models import CustomerCreditLimit


class CreditLimitService:


    @staticmethod
    @transaction.atomic
    def calculate_total_due(customer, currency):
        """
        total_due = posted + (unpaid/partial) invoice'larning due_amount yig'indisi.
        """
        agg = (
            Invoice.objects.filter(
                customer=customer,
                currency=currency,
                status=Status.POSTED,
                payment_status__in=[PaymentStatus.UNPAID, PaymentStatus.PARTIAL],
            )
            .aggregate(total=Sum("due_amount"))
        )
        return agg["total"] or Decimal("0.00")

    @staticmethod
    @transaction.atomic
    def recalculate_for_customer(customer, currency):
        """
        Customer'ning active credit limitini topib (bo'lsa) total_due/remaining_creditni yangilaydi.
        """
        credit = CustomerCreditLimit.objects.filter(
            partner=customer,
            currency=currency,
            active=True,
        ).first()

        if not credit:
            return None

        total_due = CreditLimitService.calculate_total_due(customer, currency)
        remaining = (credit.credit_limit or Decimal("0.00")) - total_due

        CustomerCreditLimit.objects.filter(pk=credit.pk).update(
            total_due=total_due,
            remaining_credit=remaining,
        )
        credit.refresh_from_db()
        return credit

    @staticmethod
    @transaction.atomic
    def recalculate_credit(credit: CustomerCreditLimit):
        """
        Agar sizda credit object bo'lsa, shuni recalculation qiladi.
        """
        total_due = CreditLimitService.calculate_total_due(credit.partner, credit.currency)
        remaining = (credit.credit_limit or Decimal("0.00")) - total_due

        CustomerCreditLimit.objects.filter(pk=credit.pk).update(
            total_due=total_due,
            remaining_credit=remaining,
        )
        credit.refresh_from_db()
        return credit