import pika

class RabbitMQService:
    def __init__(self, host, queue_name):
        self.host = host
        self.queue_name = queue_name
        self.connection = pika.BlockingConnection(pika.ConnectionParameters(host=self.host))
        self.channel = self.connection.channel()
        self.channel.queue_declare(queue=self.queue_name, durable=True)

    def consume_tasks(self, callback_function):
        print(f"[*] Menunggu pesan di antrian '{self.queue_name}'. Untuk keluar, tekan CTRL+C")
        self.channel.basic_consume(queue=self.queue_name, on_message_callback=callback_function)
        self.channel.start_consuming()

    def close(self):
        if self.connection and self.connection.is_open:
            self.connection.close()