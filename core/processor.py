import time
import random
import os
# HAPUS TANDA TITIK (.) DARI IMPORT DI BAWAH INI
from services.reporting_service import ReportingService

class VideoProcessor:
    def __init__(self, reporting_service: ReportingService):
        self.reporting_service = reporting_service

    def analyze(self, video_path: str):
        # --- SIMULASI ANALISIS AI ---
        print(" [->] Memulai simulasi analisis AI...")
        time.sleep(random.randint(2, 5))

        is_anomaly = 'test' in os.path.basename(video_path).lower()

        if is_anomaly:
            print(" [!] Anomali terdeteksi!")
            self.reporting_service.send_report()
        else:
            print(" [-] Tidak ada anomali yang ditemukan.")