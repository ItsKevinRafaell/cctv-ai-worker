import os
import cv2
import time
import numpy as np
import tensorflow as tf
from collections import deque
from services.reporting_service import ReportingService

class VideoProcessor:
    def __init__(self, reporting_service: ReportingService, model_path: str):
        self.reporting_service = reporting_service
        self.image_height = 64
        self.image_width = 64
        self.sequence_length = 50
        
        try:
            print(f"[*] Memuat model dari {model_path}...")
            self.model = tf.keras.models.load_model(model_path)
            print("✅ Model berhasil dimuat.")
        except Exception as e:
            print(f"❌ Gagal memuat model: {e}")
            self.model = None

    def _extract_frames(self, video_path: str):
        frames_deque = deque(maxlen=self.sequence_length)
        cap = cv2.VideoCapture(video_path)
        if not cap.isOpened():
            print(f"Error: Gagal membuka video {video_path}")
            return None, 0
        
        results = []
        while True:
            ret, frame = cap.read()
            if not ret:
                break

            small = cv2.resize(frame, (self.image_width, self.image_height))
            small = small.astype(np.float32) / 255.0
            frames_deque.append(small)

            if len(frames_deque) == self.sequence_length:
                seq = np.array(frames_deque, dtype=np.float32)
                seq = np.expand_dims(seq, axis=0)
                preds = self.model.predict(seq, verbose=0)
                results.append(preds[0]) # simpan hasil prediksi
                frames_deque.clear() # Kosongkan untuk sequence berikutnya
        
        cap.release()
        
        if not results:
            return None, 0 # Tidak ada sequence yang diproses
        
        # Ambil probabilitas anomali tertinggi dari semua sequence dalam klip
        max_anomaly_prob = float(max(p[0] for p in results))
        return results, max_anomaly_prob

    def analyze(self, task: dict):
        video_url = task.get('video_url')
        video_path = task.get('video_path')
        
        if not video_path:
            print("[!] Pesan tidak valid, tidak ada 'video_path'.")
            return

        if self.model is None:
            print("[!] Model tidak tersedia. Analisis dibatalkan.")
            return

        print(f" [->] Memulai analisis nyata untuk video di path: {video_path}")
        
        results, max_anomaly_prob = self._extract_frames(video_path)
        
        if results is None:
            print("[!] Gagal mengekstrak frame yang cukup. Analisis dibatalkan.")
            return

        print(f" [✔] Analisis selesai. Kepercayaan Anomali Tertinggi: {max_anomaly_prob:.4f}")

        # Putuskan berdasarkan probabilitas anomali tertinggi
        if max_anomaly_prob >= 0.5:
            print(" [!] Anomali terdeteksi!")
            self.reporting_service.send_report(max_anomaly_prob, video_url)
        else:
            print(" [-] Tidak ada anomali yang ditemukan.")