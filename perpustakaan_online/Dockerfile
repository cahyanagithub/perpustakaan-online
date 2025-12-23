# 1. Gunakan Python versi tertentu sebagai base image
FROM python:3.11-slim

# 2. Set working directory di dalam container
WORKDIR /usr/src/app

# 3. Nonaktifkan output buffering (penting untuk log)
ENV PYTHONUNBUFFERED 1

# 4. Salin requirements.txt dan instal dependensi
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# 5. Salin semua file proyek Anda ke dalam container
COPY . .

# 6. Perintah yang akan dieksekusi saat container dijalankan
# Kita gunakan Gunicorn untuk menjalankan aplikasi Django
CMD ["gunicorn", "perpustakaan_online.wsgi:application", "--bind", "0.0.0.0:8000"]