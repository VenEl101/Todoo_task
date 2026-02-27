from rest_framework.routers import DefaultRouter

from apps.approvals.views import SaleApprovalViewSet

router = DefaultRouter()

router.register("", SaleApprovalViewSet, basename="approval")

urlpatterns = router.urls

