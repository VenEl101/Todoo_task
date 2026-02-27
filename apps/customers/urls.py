from rest_framework import routers

from apps.customers.views import CustomerViewSet

router = routers.DefaultRouter()


router.register('', CustomerViewSet, basename='customers')

urlpatterns = router.urls
