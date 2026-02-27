from rest_framework import serializers

from apps.credit.models import CustomerCreditLimit


class CustomerCreditLimitSerializer(serializers.ModelSerializer):
    class Meta:
        model = CustomerCreditLimit
        fields = [
            "id",
            "partner",
            "credit_limit",
            "currency",
            "active",
            "note",
            "total_due",
            "remaining_credit",
            "created_at",
            "updated_at",
        ]
        read_only_fields = ["id", "total_due", "remaining_credit", "created_at", "updated_at"]

    def validate_credit_limit(self, value):
        if value <= 0:
            raise serializers.ValidationError("credit_limit 0 dan katta bo‘lishi kerak.")
        return value