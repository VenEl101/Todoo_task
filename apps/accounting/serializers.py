from rest_framework import serializers

from apps.accounting.models.invoice import Invoice


class InvoiceSerializer(serializers.ModelSerializer):
    class Meta:
        model = Invoice
        fields = [
            "id",
            "customer",
            "currency",
            "total_amount",
            "due_amount",
            "status",
            "payment_status",
            "created_at",
        ]
        read_only_fields = ["id", "created_at"]

    def validate(self, attrs):
        total_amount = attrs.get("total_amount", getattr(self.instance, "total_amount", None))
        due_amount = attrs.get("due_amount", getattr(self.instance, "due_amount", None))

        if total_amount is not None and total_amount <= 0:
            raise serializers.ValidationError({"total_amount": "0 dan katta bo‘lishi kerak."})

        if due_amount is not None and due_amount < 0:
            raise serializers.ValidationError({"due_amount": "manfiy bo‘lishi mumkin emas."})

        if total_amount is not None and due_amount is not None and due_amount > total_amount:
            raise serializers.ValidationError({"due_amount": "total_amount dan katta bo‘la olmaydi."})

        return attrs