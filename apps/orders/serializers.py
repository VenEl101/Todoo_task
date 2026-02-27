from rest_framework import serializers
from apps.orders.models import Order


class OrderListSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = ["id", "customer", "currency", "amount_total", "status", "created_at"]
        read_only_fields = ["id", "status", "created_at"]


class OrderCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = ["customer", "currency", "amount_total"]

    def validate_amount_total(self, amount_total):
        if amount_total is None or amount_total <= 0:
            raise serializers.ValidationError("amount_total 0 dan katta bo‘lishi kerak.")
        return amount_total


class OrderUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Order
        fields = ["customer", "currency", "amount_total"]

    def validate_amount_total(self, amount_total):
        if amount_total is not None and amount_total <= 0:
            raise serializers.ValidationError("amount_total 0 dan katta bo‘lishi kerak.")
        return amount_total