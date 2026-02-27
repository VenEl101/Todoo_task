from django.contrib import admin
from django.urls import path, include
from django.conf import settings
from django.conf.urls.static import static

from drf_yasg.views import get_schema_view
from drf_yasg import openapi
from rest_framework.permissions import AllowAny

from .views import welcome, get_logged_errors

schema_view = get_schema_view(
    openapi.Info(
        title="Todoo API",
        default_version='v1',
        description="Swagger documentation for User API endpoints.",
        contact=openapi.Contact(email="example@gmail.com"),
        license=openapi.License(name="BSD License"),
    ),
    public=True,
    patterns=[
        path('api/', include('apps.api_urls')),

    ]
)

urlpatterns = [
    path("", welcome, name="index"),
    path("logs-all/", get_logged_errors, name="errors"),
    path("admin/", admin.site.urls),

    # Swagger
    path("swagger/", schema_view.with_ui("swagger", cache_timeout=0), name="swagger-ui"),

    # API routes
    path("api/", include("apps.api_urls")),


]

if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)