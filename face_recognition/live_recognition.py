import cv2
import streamlit as st

from streamlit_webrtc import (
    VideoProcessorBase,
    WebRtcMode,
    webrtc_streamer
)

from database.database import get_face_embeddings
from face_recognition.recognizer import detect_and_recognize


class FaceRecognitionProcessor(VideoProcessorBase):

    def __init__(self):

        self.registered_faces = get_face_embeddings()

    def recv(self, frame):

        image = frame.to_ndarray(format="bgr24")

        results = detect_and_recognize(
            image,
            self.registered_faces
        )

        for result in results:

            x = result["x"]
            y = result["y"]
            w = result["w"]
            h = result["h"]

            name = result["student_id"]
            similarity = result["similarity"]

            # Unknown threshold for now
            if similarity < 0.70:

                name = "Unknown"

            # Bounding box
            cv2.rectangle(
                image,
                (x, y),
                (x + w, y + h),
                (0, 255, 0),
                2
            )

            # Label
            label = f"{name} ({similarity:.2f})"

            # Label background
            (text_width, text_height), baseline = cv2.getTextSize(
                label,
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                2
            )

            cv2.rectangle(
                image,
                (x, y - text_height - 12),
                (x + text_width + 8, y),
                (0, 255, 0),
                -1
            )

            cv2.putText(
                image,
                label,
                (x + 4, y - 6),
                cv2.FONT_HERSHEY_SIMPLEX,
                0.6,
                (0, 0, 0),
                2
            )

        return frame.from_ndarray(
            image,
            format="bgr24"
        )


def show_live_recognition():

    st.title("🎥 Live Face Recognition")

    st.write(
        "The camera will recognize registered students "
        "and display their names on their faces."
    )

    registered_faces = get_face_embeddings()

    if not registered_faces:

        st.warning(
            "No registered students found. "
            "Register at least one student first."
        )

        return

    st.success(
        f"{len(registered_faces)} face(s) loaded."
    )

    webrtc_streamer(
        key="face-recognition",
        mode=WebRtcMode.SENDRECV,
        video_processor_factory=FaceRecognitionProcessor,
        media_stream_constraints={
            "video": True,
            "audio": False
        },
        async_processing=True
    )