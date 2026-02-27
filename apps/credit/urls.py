from rest_framework.routers import DefaultRouter

from apps.credit.views import CustomerCreditLimitViewSet

router = DefaultRouter()

router.register("", CustomerCreditLimitViewSet, basename="credit_limit")

urlpatterns = router.urls