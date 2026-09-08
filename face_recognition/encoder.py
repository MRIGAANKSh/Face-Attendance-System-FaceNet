from deepface import DeepFace


MODEL_NAME = "Facenet"


def generate_embedding(image_path):

    result = DeepFace.represent(
        img_path=image_path,
        model_name=MODEL_NAME,
        enforce_detection=True
    )

    return result[0]["embedding"]