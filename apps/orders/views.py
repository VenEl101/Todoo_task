from django.db import transaction
from rest_framework import status, mixins
from rest_framework.decorators import action
from rest_framework.response import Response
from rest_framework.viewsets import GenericViewSet

from apps.approvals.models import SaleApprovalRequest
from apps.orders.models import Order
from apps.orders.serializers import OrderCreateSerializer, OrderUpdateSerializer, OrderListSerializer
from apps.orders.services import OrderService
from common.permissions import IsSales


class OrderViewSet(mixins.ListModelMixin,
                   mixins.CreateModelMixin,
                   mixins.UpdateModelMixin,
                   mixins.DestroyModelMixin,
                   GenericViewSet):

    queryset = Order.objects.select_related("customer", "currency")
    permission_classes = [IsSales]
    http_method_names = ["get", "post", "patch", "delete"]

    def get_serializer_class(self):
        if self.action == "create":
            return OrderCreateSerializer
        elif self.action in ["update", "partial_update"]:
            return OrderUpdateSerializer

        return OrderListSerializer

    @transaction.atomic
    def perform_create(self, serializer):
        order = serializer.save()


        SaleApprovalRequest.objects.get_or_create(
            sale_order=order,
            defaults={
                "requested_by": self.request.user,
                "state": "draft",
            },
        )


    @action(detail=True, methods=["post"])
    def confirm(self, request, pk=None):
        order = self.get_object()
        OrderService.confirm(order, requested_by=request.user)
        return Response({"detail": "Order tasdiqlandi"}, status=status.HTTP_200_OK)