from rest_framework import viewsets, status
from rest_framework.decorators import action
from rest_framework.response import Response

from apps.approvals.models import SaleApprovalRequest
from apps.approvals.serializers import SaleApprovalSerializer, ApprovalRejectSerializer
from apps.approvals.services import ApprovalService
from common.permissions import IsSalesManager


class SaleApprovalViewSet(viewsets.ReadOnlyModelViewSet):
    queryset = SaleApprovalRequest.objects.select_related("sale_order", "requested_by", "approved_by")
    serializer_class = SaleApprovalSerializer
    permission_classes = [IsSalesManager]


    def get_serializer_class(self):
        if self.action == "reject":
            return ApprovalRejectSerializer

        if self.action == "approve":
            return None

        return SaleApprovalSerializer

    @action(detail=True, methods=["post"])
    def approve(self, request, pk=None):
        approval = self.get_object()
        ApprovalService.approve(approval, approved_by=request.user)
        return Response({"detail": "Approval tasdiqlandi (order auto-confirm)"}, status=status.HTTP_200_OK)

    @action(detail=True, methods=["post"])
    def reject(self, request, pk=None):
        approval = self.get_object()

        serializer = self.get_serializer(data=request.data)
        serializer.is_valid(raise_exception=True)

        ApprovalService.reject(
            approval,
            approved_by=request.user,
            reason=serializer.validated_data["reject_reason"],
        )
        return Response({"detail": "Approval rad etildi"}, status=status.HTTP_200_OK)