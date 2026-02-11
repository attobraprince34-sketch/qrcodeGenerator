from django.contrib import admin
from qr_app.models import qr
# Register your models here.
class qrAdmin(admin.ModelAdmin):
    list_display = (
        "titre",
        "lien",
        "image",
        "date_creat",
    )


admin.site.register(qr, qrAdmin)