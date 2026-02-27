from typing import cast

from rest_framework import mixins
from rest_framework.viewsets import ModelViewSet, GenericViewSet

from apps.accounting.models.invoice import Invoice
from apps.accounting.serializers import InvoiceSerializer
from apps.credit.services import CreditLimitService
from common.permissions import IsAccountingManager


class InvoiceViewSet(mixins.ListModelMixin,
                     mixins.UpdateModelMixin,
                     mixins.DestroyModelMixin,
                     GenericViewSet):

    queryset = Invoice.objects.select_related("customer", "currency")
    serializer_class = InvoiceSerializer
    http_method_names = ["get", "patch", "delete"]
    permission_classes = [IsAccountingManager]

    def perform_update(self, serializer: InvoiceSerializer):
        invoice = cast(Invoice, serializer.save())
        CreditLimitService.recalculate_for_customer(invoice.customer, invoice.currency)