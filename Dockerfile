FROM python:3.10-slim

WORKDIR /app

RUN apt-get update && apt-get install -y ffmpeg libsm6 libxext6 && rm -rf /var/lib/apt/lists/*

COPY requirements.txt .

# Pakai TensorFlow CPU dan OpenCV headless
RUN pip install --no-cache-dir -r requirements.txt && \
    pip uninstall -y tensorflow opencv-python && \
    pip install --no-cache-dir tensorflow-cpu opencv-python-headless

ENV CUDA_VISIBLE_DEVICES=-1

COPY . .

CMD ["python", "worker.py"]
