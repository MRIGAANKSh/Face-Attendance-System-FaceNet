import utils.transport
import utils.session
import streamlit as st
import os
import uuid


from face_recognition.live_recognition import show_live_recognition

from database.database import (
    initialize_database,
    add_student,
    get_students
)
from face_recognition.encoder import generate_embedding

from database.database import (
    initialize_database,
    add_student,
    get_students,
    add_face_embedding
)
from database.database import (
    initialize_database,
    add_student,
    get_students,
    add_face_embedding,
    get_face_embeddings
)

from face_recognition.recognizer import recognize_face

# -----------------------------
# Page configuration
# -----------------------------

st.set_page_config(
    page_title="AI Face Attendance",
    page_icon="🎓",
    layout="wide"
)


# -----------------------------
# Initialize database
# -----------------------------

initialize_database()


# -----------------------------
# Sidebar
# -----------------------------

st.sidebar.title("🎓 AI Attendance")

page = st.sidebar.radio(
    "Navigation",
    [
        "Dashboard",
        "Register Student",
        "Students",
        "Live Recognition",
        "Attendance",
        "Movement Logs"
    ]
)

# -----------------------------
# Dashboard
# -----------------------------

if page == "Dashboard":

    st.title("🎓 AI Face Attendance System")

    st.subheader("Campus Overview")

    students = get_students()

    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "👨‍🎓 Students",
            len(students)
        )

    with col2:
        st.metric(
            "🟢 Currently Inside",
            0
        )

    with col3:
        st.metric(
            "📋 Today's Attendance",
            0
        )

    with col4:
        st.metric(
            "📍 Locations",
            0
        )

    st.divider()

    st.info(
        "Face recognition and attendance modules will be added next."
    )


# -----------------------------
# Register Student
# -----------------------------
elif page == "Register Student":

    st.title("👨‍🎓 Register Student")

    st.write(
        "Register the student's details and capture their face."
    )

    student_id = st.text_input(
        "Student ID",
        placeholder="2026CSE001"
    )

    name = st.text_input(
        "Full Name",
        placeholder="Rahul Sharma"
    )

    department = st.selectbox(
        "Department",
        [
            "Computer Science",
            "Information Technology",
            "Electronics",
            "Mechanical",
            "Civil",
            "Other"
        ]
    )

    st.subheader("📷 Capture Face")

    image = st.camera_input(
        "Take a photo"
    )

    if st.button("Register Student"):

        if not student_id or not name:

            st.error(
                "Student ID and Name are required."
            )

        elif image is None:

            st.error(
                "Please capture a face image."
            )

        else:

            os.makedirs(
                "data/faces",
                exist_ok=True
            )

            filename = (
                f"{student_id}_"
                f"{uuid.uuid4().hex}.jpg"
            )

            image_path = os.path.join(
                "data/faces",
                filename
            )

            with open(image_path, "wb") as file:
                file.write(image.getbuffer())

            try:

                embedding = generate_embedding(
                    image_path
                )

                success = add_student(
                    student_id,
                    name,
                    department
                )

                if not success:

                    st.error(
                        "Student ID already exists."
                    )

                else:

                    add_face_embedding(
                        student_id,
                        embedding
                    )

                    st.success(
                        f"✅ {name} registered successfully!"
                    )

                    st.write(
                        f"Embedding dimensions: "
                        f"{len(embedding)}"
                    )

            except Exception as e:

                st.error(
                    f"Face processing failed: {e}"
                )

# -----------------------------
# Students
# -----------------------------

elif page == "Students":

    st.title("👨‍🎓 Registered Students")

    students = get_students()

    if not students:

        st.info("No students registered yet.")

    else:

        for student in students:

            student_db_id = student[0]
            student_id = student[1]
            name = student[2]
            department = student[3]
            created_at = student[4]

            with st.container():

                col1, col2, col3, col4 = st.columns(4)

                col1.write(f"**ID:** {student_id}")
                col2.write(f"**Name:** {name}")
                col3.write(f"**Department:** {department}")
                col4.write(f"**Registered:** {created_at}")

                st.divider()


# -----------------------------
# Attendance
# -----------------------------

elif page == "Attendance":

    st.title("📷 Face Recognition")

    st.write(
        "Capture a face to identify a registered student."
    )

    image = st.camera_input(
        "Capture face"
    )

    if image is not None:

        os.makedirs(
            "data/temp",
            exist_ok=True
        )

        image_path = os.path.join(
            "data/temp",
            "recognition.jpg"
        )

        with open(image_path, "wb") as file:
            file.write(image.getbuffer())

        registered_faces = get_face_embeddings()

        if not registered_faces:

            st.warning(
                "No registered faces found."
            )

        else:

            with st.spinner(
                "Recognizing face..."
            ):

                student_id, similarity = recognize_face(
                    image_path,
                    registered_faces
                )

            if student_id is None:

                st.error(
                    "❌ No face detected."
                )

            else:

                st.write(
                    f"Best match: **{student_id}**"
                )

                st.write(
                    f"Similarity: **{similarity:.3f}**"
                )

# -----------------------------
# Movement Logs
# -----------------------------

elif page == "Movement Logs":

    st.title("🚶 Movement Logs")

    st.info(
        "Entry and exit records will appear here."
    )


elif page == "Live Recognition":

    show_live_recognition()