
from rest_framework import viewsets

from apps.customers.models import Customer
from apps.customers.serializers import CustomerCreateSerializer, CustomerUpdateSerializer, CustomerListSerializer


# Create your views here.



class CustomerViewSet(viewsets.ModelViewSet):
    queryset = Customer.objects.select_related("user")
    http_method_names = ['get', 'post', 'patch', 'delete']


    def get_serializer_class(self):
        if self.action == "create":
            return CustomerCreateSerializer
        elif self.action in ["update", "partial_update"]:
            return CustomerUpdateSerializer

        return CustomerListSerializer

    def perform_create(self, serializer):
        serializer.save(user=self.request.user)
