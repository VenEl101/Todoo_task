from rest_framework.viewsets import ModelViewSet

from apps.credit.models import CustomerCreditLimit
from apps.credit.serializers import CustomerCreditLimitSerializer
from apps.credit.services import CreditLimitService
from common.permissions import CreditLimitPermission


class CustomerCreditLimitViewSet(ModelViewSet):
    queryset = CustomerCreditLimit.objects.select_related("partner", "currency")
    serializer_class = CustomerCreditLimitSerializer
    http_method_names = ['get', 'post', 'patch', 'delete']
    permission_classes = [CreditLimitPermission]

    def perform_create(self, serializer):
        obj = serializer.save()
        CreditLimitService.recalculate_credit(obj)

    def perform_update(self, serializer):
        obj = serializer.save()
        CreditLimitService.recalculate_credit(obj)