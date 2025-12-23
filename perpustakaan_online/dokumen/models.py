# dokumen/models.py
from django.db import models

class Kategori(models.Model):
    nama = models.CharField(max_length=50, unique=True)

    def __str__(self):
        return self.nama

class Dokumen(models.Model):
    judul = models.CharField(max_length=200)
    file_pdf = models.FileField(upload_to='dokumen_pdf/')
    kategori = models.ForeignKey(Kategori, on_delete=models.CASCADE, related_name='dokumen')

    def __str__(self):
        return self.judul