import cv2
import numpy as np
from collections import deque
import tensorflow as tf
import sys

# --- Config (sesuaikan dengan modelmu) ---
IMAGE_HEIGHT, IMAGE_WIDTH = 64, 64
SEQUENCE_LENGTH = 50
MODEL_PATH = "mod.h5"

# Load model
model = tf.keras.models.load_model(MODEL_PATH)

def analyze_video_clip(path_video):
    cap = cv2.VideoCapture(path_video)
    if not cap.isOpened():
        print(f"Error membuka video: {path_video}")
        return

    frames_deque = deque(maxlen=SEQUENCE_LENGTH)

    while True:
        ret, frame = cap.read()
        if not ret:
            break

        # Resize dan normalisasi
        small = cv2.resize(frame, (IMAGE_WIDTH, IMAGE_HEIGHT))
        small = small.astype(np.float32) / 255.0

        frames_deque.append(small)

        # Jika sudah cukup frame, prediksi
        if len(frames_deque) == SEQUENCE_LENGTH:
            seq = np.array(frames_deque, dtype=np.float32)
            seq = np.expand_dims(seq, axis=0)  # batch size 1

            preds = model.predict(seq, verbose=0)  # prediksi
            anomaly_prob = float(preds[0][0])
            normal_prob = float(preds[0][1])

            print(f"Anomaly Probability: {anomaly_prob:.4f}, Normal Probability: {normal_prob:.4f}")

            # Reset deque kalau mau analisa lagi (optional)
            frames_deque.clear()

    cap.release()


if __name__ == "__main__":
    if len(sys.argv) != 2:
        print("Usage: python ai_worker.py path_to_video_clip")
        sys.exit(1)

    video_path = sys.argv[1]
    analyze_video_clip(video_path)
