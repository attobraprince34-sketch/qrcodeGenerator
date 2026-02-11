
from django.contrib import admin
from django.urls import path
from qr_app.views import *
from qr_code import settings
from django.conf.urls.static import static

urlpatterns = [
    path("", index, name="index"),
    path("/hisoriques", historiques, name="historiques")
]

urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)