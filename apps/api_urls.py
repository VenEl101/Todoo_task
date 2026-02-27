from django.urls import path, include


urlpatterns = [
    path('invoices/', include('apps.accounting.urls')),
    path('approvals/', include('apps.approvals.urls')),
    path('credit/', include('apps.credit.urls')),
    path('order/', include('apps.orders.urls')),
    path('auth/',include('apps.users.urls')),
    path('customer/', include('apps.customers.urls')),
]