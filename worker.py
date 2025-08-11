import os
import sys
import json
from core.processor import VideoProcessor
from services.mq_service import RabbitMQService
from services.reporting_service import ReportingService

# --- PENGATURAN ---
RABBITMQ_HOST = 'rabbitmq'
MAIN_BACKEND_HOST = 'api_main'
QUEUE_NAME = 'video_analysis_tasks'
MAIN_BACKEND_URL = f'http://{MAIN_BACKEND_HOST}:8080'
MODEL_PATH = "mod.h5"

def main():
    # Inisialisasi semua layanan
    reporting_service = ReportingService(base_url=MAIN_BACKEND_URL)
    video_processor = VideoProcessor(reporting_service=reporting_service, model_path=MODEL_PATH)
    mq_service = RabbitMQService(host=RABBITMQ_HOST, queue_name=QUEUE_NAME)

    def on_task_received(ch, method, properties, body):
        print(f" [x] Menerima tugas baru: {body.decode()}")
        task = json.loads(body)
        video_processor.analyze(task)
        ch.basic_ack(delivery_tag=method.delivery_tag)

    try:
        mq_service.consume_tasks(on_task_received)
    except KeyboardInterrupt:
        print('Interrupted')
        mq_service.close()
        sys.exit(0)
    except Exception as e:
        print(f" [!] Terjadi kesalahan fatal saat menghubungkan ke RabbitMQ: {e}")
        sys.exit(1)

if __name__ == '__main__':
    main()