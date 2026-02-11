
from django.contrib import admin
from django.urls import path, include
from django.conf.urls import static
from qr_code import settings

urlpatterns = [
    path('admin/', admin.site.urls),
    path("", include("qr_app.urls"))
]

