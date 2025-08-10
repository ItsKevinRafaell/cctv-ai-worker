import requests
import random

class ReportingService:
    def __init__(self, base_url):
        self.url = f"{base_url}/api/report-anomaly"

    def send_report(self):
        # Untuk sekarang, kita gunakan ID kamera palsu
        # Nantinya ini akan didapat dari pesan tugas
        report_payload = {
            'camera_id': 3,
            'anomaly_type': 'simulated_fighting',
            'confidence': round(random.uniform(0.85, 0.98), 2)
        }
        
        print(f" [->] Mengirim laporan ke Backend Utama: {report_payload}")
        try:
            response = requests.post(self.url, json=report_payload, timeout=10)
            if response.status_code == 200:
                print(" [✔] Laporan berhasil dikirim.")
            else:
                print(f" [!] Gagal mengirim laporan. Status: {response.status_code}, Pesan: {response.text}")
        except requests.exceptions.RequestException as e:
            print(f" [!] Terjadi kesalahan saat menghubungi Backend Utama: {e}")