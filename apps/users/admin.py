from django.contrib import admin
from django.contrib.auth.admin import UserAdmin as DjangoUserAdmin
from apps.users.models import User


@admin.register(User)
class UserAdmin(DjangoUserAdmin):
    ordering = ("-id",)
    list_display = ("id", "email", "role", "is_active", "is_staff", "is_superuser")
    list_filter = ("role", "is_active", "is_staff", "is_superuser")
    search_fields = ("email", "first_name", "last_name")

    fieldsets = (
        (None, {"fields": ("email", "password")}),
        ("Info", {"fields": ("first_name", "last_name", "role")}),
        ("Permissions", {"fields": ("is_active", "is_staff", "is_superuser", "user_permissions")}),
        ("Dates", {"fields": ("last_login", "date_joined")}),
    )
    add_fieldsets = (
        (None, {"classes": ("wide",), "fields": ("email", "password1", "password2", "role", "is_active", "is_staff")}),
    )

    @admin.action(description="Role: Sales User")
    def make_sales(self, request, qs): qs.update(role="sales")

    @admin.action(description="Role: Sales Manager")
    def make_sales_manager(self, request, qs): qs.update(role="sales_manager")

    @admin.action(description="Role: Accounting Manager")
    def make_accounting_manager(self, request, qs): qs.update(role="accounting_manager")

    actions = ("make_sales", "make_sales_manager", "make_accounting_manager")