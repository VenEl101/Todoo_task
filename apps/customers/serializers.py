from rest_framework import serializers

from apps.customers.models import Customer


class CustomerListSerializer(serializers.ModelSerializer):

    class Meta:
        model = Customer
        fields = ["id", "first_name", "last_name", "email", "phone", "address"]




class CustomerCreateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Customer
        fields = ["first_name", "last_name", "email", "phone", "address"]

    def validate_phone(self, phone: str) -> str:
        phone = str(phone).strip()

        if not phone.startswith("998"):
            raise serializers.ValidationError("Telefon raqam 998 bilan boshlanishi kerak. Masalan: 998901234567")

        return phone

    def validate_address(self, address: str) -> str:
        address = (address or "").strip()
        return address



class CustomerUpdateSerializer(serializers.ModelSerializer):
    class Meta:
        model = Customer
        fields = ["id", "first_name", "last_name", "email", "phone", "address"]

    def validate_phone(self, phone: str) -> str:
        phone = str(phone).strip()

        if not phone.startswith("998"):
            raise serializers.ValidationError("Telefon raqam 998 bilan boshlanishi kerak. Masalan: 998901234567")

        return phone

    def validate_address(self, address: str) -> str:
        return (address or "").strip()

    def update(self, instance, validated_data):
        for field, value in validated_data.items():
            setattr(instance, field, value)
        instance.save()
        return instance