import numpy as np
from deepface import DeepFace


MODEL_NAME = "Facenet"


def get_embedding(image):
    result = DeepFace.represent(
        img_path=image,
        model_name=MODEL_NAME,
        enforce_detection=True
    )

    return np.array(result[0]["embedding"])


def cosine_similarity(a, b):

    a = np.array(a)
    b = np.array(b)

    denominator = (
        np.linalg.norm(a) *
        np.linalg.norm(b)
    )

    if denominator == 0:
        return 0

    return np.dot(a, b) / denominator


def recognize_face(image, registered_faces):

    try:
        query_embedding = get_embedding(image)

    except Exception:
        return None, 0

    best_student = None
    best_similarity = -1

    for student_id, embedding in registered_faces:

        similarity = cosine_similarity(
            query_embedding,
            embedding
        )

        if similarity > best_similarity:

            best_similarity = similarity
            best_student = student_id

    return best_student, best_similarity




def detect_and_recognize(frame, registered_faces):
    """
    Detect all faces in a frame and recognize them.

    Returns:
        list of dictionaries containing:
        x, y, w, h, student_id, similarity
    """

    results = []

    try:

        faces = DeepFace.extract_faces(
            img_path=frame,
            detector_backend="opencv",
            enforce_detection=False,
            align=True
        )

    except Exception:
        return results

    for face in faces:

        facial_area = face.get("facial_area", {})

        x = facial_area.get("x", 0)
        y = facial_area.get("y", 0)
        w = facial_area.get("w", 0)
        h = facial_area.get("h", 0)

        if w <= 0 or h <= 0:
            continue

        face_image = face["face"]

        try:

            embedding_result = DeepFace.represent(
                img_path=face_image,
                model_name=MODEL_NAME,
                detector_backend="skip",
                enforce_detection=False
            )

            query_embedding = embedding_result[0]["embedding"]

            student_id, similarity = recognize_face_embedding(
                query_embedding,
                registered_faces
            )

            results.append({
                "x": x,
                "y": y,
                "w": w,
                "h": h,
                "student_id": student_id,
                "similarity": similarity
            })

        except Exception:

            results.append({
                "x": x,
                "y": y,
                "w": w,
                "h": h,
                "student_id": "Unknown",
                "similarity": 0.0
            })

    return results