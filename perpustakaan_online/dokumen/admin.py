# dokumen/admin.py
from django.contrib import admin
from .models import Kategori, Dokumen

admin.site.register(Kategori)
admin.site.register(Dokumen)