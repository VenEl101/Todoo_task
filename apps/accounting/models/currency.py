
from django.db import models


class Currency(models.Model):
    code = models.CharField(max_length=10, unique=True)  # USD, UZS
    name = models.CharField(max_length=50)

    class Meta:
        db_table = "common_currency"

    def __str__(self):
        return self.code