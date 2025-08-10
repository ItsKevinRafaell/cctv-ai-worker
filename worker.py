import json
import os
import sys
from core.processor import VideoProcessor
from services.mq_service import RabbitMQService
from services.reporting_service import ReportingService

# --- PENGATURAN ---
RABBITMQ_HOST = os.getenv('RABBITMQ_HOST', 'rabbitmq')
MAIN_BACKEND_HOST = os.getenv('MAIN_BACKEND_HOST', 'api_main')
QUEUE_NAME = 'video_analysis_tasks'
MAIN_BACKEND_URL = f'http://{MAIN_BACKEND_HOST}:8080'

def main():
    # Inisialisasi semua layanan
    reporting_service = ReportingService(base_url=MAIN_BACKEND_URL)
    video_processor = VideoProcessor(reporting_service=reporting_service)
    mq_service = RabbitMQService(host=RABBITMQ_HOST, queue_name=QUEUE_NAME)

    def on_task_received(ch, method, properties, body):
        """Fungsi ini akan dieksekusi setiap kali ada pesan masuk."""
        print(f" [x] Menerima tugas baru: {body.decode()}")
        task = json.loads(body)
        video_path = task.get('video_path')

        if video_path:
            video_processor.analyze(video_path)
        else:
            print(" [!] Pesan tidak valid, tidak ada 'video_path'.")

        # Konfirmasi bahwa pesan sudah selesai diproses
        ch.basic_ack(delivery_tag=method.delivery_tag)

    try:
        mq_service.consume_tasks(on_task_received)
    except KeyboardInterrupt:
        print('Interrupted')
        mq_service.close()
        sys.exit(0)

if __name__ == '__main__':
    main()