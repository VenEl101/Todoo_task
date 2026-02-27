from rest_framework.permissions import BasePermission, SAFE_METHODS


def is_auth(u) -> bool:
    return bool(u) and getattr(u, "is_authenticated", False)


class IsSales(BasePermission):
    def has_permission(self, request, view):
        user = request.user
        return is_auth(user) and (user.is_superuser or user.role in ["sales", "sales_manager"])


class IsSalesManager(BasePermission):
    def has_permission(self, request, view):
        user = request.user
        return is_auth(user) and (user.is_superuser or user.role == "sales_manager")


class IsAccountingManager(BasePermission):
    def has_permission(self, request, view):
        user = request.user
        return is_auth(user) and (user.is_superuser or user.role == "accounting_manager")


class CreditLimitPermission(BasePermission):

    def has_permission(self, request, view):
        user = request.user
        if not is_auth(user):
            return False
        if user.is_superuser:
            return True

        if request.method in SAFE_METHODS:
            return user.role in ["sales", "sales_manager", "accounting_manager"]

        return user.role == "accounting_manager"