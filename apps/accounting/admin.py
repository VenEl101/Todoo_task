from django.contrib import admin

from apps.accounting.models.currency import Currency
from apps.accounting.models.invoice import Invoice

# Register your models here.


admin.site.register(Currency)
admin.site.register(Invoice)