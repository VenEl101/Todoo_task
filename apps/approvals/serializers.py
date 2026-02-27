from rest_framework import serializers

from apps.approvals.models import SaleApprovalRequest


class SaleApprovalSerializer(serializers.ModelSerializer):
    class Meta:
        model = SaleApprovalRequest
        fields = [
            "id",
            "name",
            "sale_order",
            "requested_by",
            "approved_by",
            "state",
            "total_amount",
            "reject_reason",
            "created_at",
        ]
        read_only_fields = ["id", "name", "requested_by", "approved_by", "total_amount", "created_at"]


class ApprovalRejectSerializer(serializers.Serializer):
    reject_reason = serializers.CharField(min_length=1)