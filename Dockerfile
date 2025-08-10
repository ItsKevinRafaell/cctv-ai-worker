# Tahap 1: Gunakan image Python resmi yang ringan
FROM python:3.9-slim

# Tahap 2: Set direktori kerja di dalam kontainer
WORKDIR /app

# Tahap 3: Salin file requirements terlebih dahulu untuk caching yang lebih baik
COPY requirements.txt requirements.txt

# Tahap 4: Install semua library yang dibutuhkan
RUN pip install --no-cache-dir -r requirements.txt

# Tahap 5: Salin semua sisa kode proyek
COPY . .

# Tahap 6: Perintah default untuk menjalankan worker saat kontainer dimulai
CMD [ "python", "./worker.py" ]