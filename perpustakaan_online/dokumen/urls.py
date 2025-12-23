# dokumen/urls.py
from django.urls import path
from .views_x import DokumenListView

urlpatterns = [
    path('', DokumenListView.as_view(), name='home'),
]