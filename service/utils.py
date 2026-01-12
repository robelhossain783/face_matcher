import face_recognition
import numpy as np


def compare_faces(uploaded_image, stored_image_path):
    try:
        uploaded_encodings = face_recognition.face_encodings(
            face_recognition.load_image_file(uploaded_image)
        )
        stored_encodings = face_recognition.face_encodings(
            face_recognition.load_image_file(stored_image_path)
        )

        if not uploaded_encodings or not stored_encodings:
            return False, 0.0

        uploaded_encoding = uploaded_encodings[0]
        stored_encoding = stored_encodings[0]

        distance = np.linalg.norm(stored_encoding - uploaded_encoding)
        match = distance < 0.6  # 0.6 = typical threshold
        confidence = max(0, (1 - distance)) * 100  # Convert to %
        return match, round(confidence, 2)

    except Exception:
        return False, 0.0