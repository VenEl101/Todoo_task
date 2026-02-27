from django.db import models
from django.contrib.auth.models import AbstractUser
from apps.users.manager import CustomUserManager
from common import BaseModel


class Role(models.TextChoices):
    USER = "user", "User"
    SALES = "sales", "Sales User"
    SALES_MANAGER = "sales_manager", "Sales Manager"
    ACCOUNTING_MANAGER = "accounting_manager", "Accounting Manager"

class User(AbstractUser, BaseModel):
    username = None

    email = models.EmailField(max_length=254, unique=True)
    last_seen = models.DateTimeField(null=True, blank=True)

    role = models.CharField(max_length=30, choices=Role.choices, default=Role.USER)

    USERNAME_FIELD = "email"
    REQUIRED_FIELDS = []

    objects = CustomUserManager()

    class Meta:
        db_table = "users"

    def __str__(self):
        return self.email