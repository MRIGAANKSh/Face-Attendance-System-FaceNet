# 🎓 AI Face Recognition Movement & Attendance System

An AI-powered **Face Recognition, Attendance, and Movement Tracking System** designed for educational campuses.

The system uses **DeepFace + FaceNet** for facial recognition, **OpenCV** for image/video processing, **Streamlit** for the web interface, and **SQLite** for storing student and movement data.

The project is being developed incrementally, starting with **real-time face recognition** and later expanding into attendance, entry/exit tracking, multiple locations, dashboards, and analytics.

---

## 🚀 Project Overview

Traditional attendance systems require manual verification or dedicated biometric hardware.

This project provides a software-based solution where a camera can:

* Detect human faces
* Recognize registered students
* Display the student's name directly on their face
* Support multiple faces in the same camera frame
* Maintain student information
* Store facial embeddings
* Track entry and exit movements
* Generate attendance records
* Provide analytics and dashboards

### Current Development Stage

The first major feature is:

> 🎥 **Live webcam face recognition with bounding boxes and student names**

Example:

```text
┌─────────────────────────────────────┐
│                                     │
│        ┌─────────────────┐          │
│        │                 │          │
│        │    STUDENT      │          │
│        │                 │          │
│        └─────────────────┘          │
│          Mrigaank (0.87)            │
│                                     │
└─────────────────────────────────────┘
```

---

# ✨ Features

## Currently Implemented

### 👨‍🎓 Student Registration

Students can be registered using:

* Student ID
* Full Name
* Department
* Face image

The system generates a facial embedding from the captured face.

### 🧠 Face Embedding Generation

DeepFace with the **FaceNet** model is used to convert a face into a numerical representation called a facial embedding.

These embeddings are stored for future recognition.

### 🎥 Live Face Recognition

The system accesses the webcam through the browser and processes the video stream.

For every detected face:

1. Face is detected
2. Facial embedding is generated
3. Embedding is compared with registered students
4. Best matching student is selected
5. Bounding box is drawn
6. Student name is displayed

### 👥 Multiple Face Recognition

Multiple faces can be detected in the same camera frame.

Each detected face is processed independently.

### ❓ Unknown Face Detection

If a detected face does not have a sufficiently high similarity with registered faces, it is displayed as:

```text
Unknown
```

---

# 🔜 Planned Features

The following features will be implemented after the basic recognition system is stable.

### 📋 Attendance Management

* Automatic attendance marking
* Date and time tracking
* Duplicate attendance prevention
* Daily attendance records
* Attendance history

### 🚶 Movement Tracking

The system will identify:

```text
ENTRY
EXIT
```

For example:

```text
Mrigaank → Main Gate → ENTRY
Mrigaank → Laboratory → ENTRY
Mrigaank → Laboratory → EXIT
Mrigaank → Main Gate → EXIT
```

### 📍 Multiple Locations

Different cameras can represent different campus locations:

* Main Gate
* Library
* Laboratory
* Classroom
* Cafeteria
* Hostel
* Administration Block

### 📊 Dashboard

The dashboard will provide:

* Total students
* Students currently inside
* Today's attendance
* Active locations
* Entry/exit statistics
* Attendance percentage

### 📈 Analytics

Future analytics may include:

* Daily attendance
* Weekly attendance
* Monthly attendance
* Student-wise attendance
* Location-wise movement
* Peak campus activity
* Entry/exit trends

### 📑 Excel Export

Attendance and movement data can be exported using:

* Pandas
* OpenPyXL

---

# 🛠️ Technology Stack

| Technology           | Purpose                                          |
| -------------------- | ------------------------------------------------ |
| **Python**           | Main programming language                        |
| **Streamlit**        | Web interface                                    |
| **DeepFace**         | Face detection and recognition pipeline          |
| **FaceNet**          | Facial embedding model                           |
| **OpenCV**           | Computer vision and video processing             |
| **NumPy**            | Numerical operations and similarity calculations |
| **SQLite**           | Database                                         |
| **Pandas**           | Data analysis and reporting                      |
| **OpenPyXL**         | Excel export                                     |
| **streamlit-webrtc** | Real-time webcam streaming                       |
| **PyAV**             | Video frame handling                             |
| **Pillow**           | Image processing                                 |
| **Plotly**           | Future dashboard visualizations                  |

---

# 🧠 How Face Recognition Works

The recognition pipeline works approximately like this:

```text
             Webcam
                │
                ▼
         Video Frame
                │
                ▼
         Face Detection
                │
                ▼
         Extract Face
                │
                ▼
       FaceNet Embedding
                │
                ▼
       Compare Embedding
                │
        ┌───────┴────────┐
        │                │
        ▼                ▼
    High Match       Low Match
        │                │
        ▼                ▼
 Student Name          Unknown
        │
        ▼
 Bounding Box
```

---

# 🔬 Face Embeddings

A face image itself is not directly compared pixel-by-pixel.

Instead, the system converts the face into a numerical vector.

For example:

```text
Face Image
    ↓
FaceNet
    ↓
[0.12, -0.45, 0.87, 0.21, ...]
```

This numerical vector represents important characteristics of the face.

During recognition, the live face is converted into another embedding and compared against the stored embeddings.

---

# 📐 Similarity Calculation

The project currently uses **Cosine Similarity**.

The formula is:

```text
              A · B
Similarity = ─────────
             ||A|| ||B||
```

Where:

* `A` = live face embedding
* `B` = registered face embedding

A value closer to `1` means the embeddings are more similar.

The system uses the best matching registered student.

Example:

```text
Student A → 0.42
Student B → 0.87
Student C → 0.51

Best Match → Student B
```

A recognition threshold is then used to decide whether the face should be considered known.

---

# 🏗️ Project Architecture

```text
                         ┌─────────────────┐
                         │     Browser     │
                         │     Webcam      │
                         └────────┬────────┘
                                  │
                                  ▼
                         ┌─────────────────┐
                         │    Streamlit    │
                         │       UI        │
                         └────────┬────────┘
                                  │
                                  ▼
                       ┌─────────────────────┐
                       │  streamlit-webrtc   │
                       └──────────┬──────────┘
                                  │
                                  ▼
                       ┌─────────────────────┐
                       │    OpenCV Frame     │
                       └──────────┬──────────┘
                                  │
                                  ▼
                       ┌─────────────────────┐
                       │      DeepFace       │
                       │   Face Detection    │
                       └──────────┬──────────┘
                                  │
                                  ▼
                       ┌─────────────────────┐
                       │       FaceNet       │
                       │  Face Embedding     │
                       └──────────┬──────────┘
                                  │
                                  ▼
                       ┌─────────────────────┐
                       │ Cosine Similarity   │
                       └──────────┬──────────┘
                                  │
                       ┌──────────┴──────────┐
                       ▼                     ▼
                 Registered              Unknown
                   Student
                       │
                       ▼
                Bounding Box
                 + Student Name
```

---

# 📁 Project Structure

```text
AI_face_attendance/
│
├── app.py
├── requirements.txt
├── README.md
│
├── database/
│   └── database.py
│
├── face_recognition/
│   ├── __init__.py
│   ├── encoder.py
│   ├── recognizer.py
│   └── live_recognition.py
│
├── data/
│   ├── faces/
│   │   └── registered face images
│   │
│   └── attendance.db
│
└── myvenv/
    └── Python virtual environment
```

---

# 📄 File Responsibilities

## `app.py`

Main Streamlit application.

It controls:

* Navigation
* Student registration
* Live recognition
* Dashboard
* Future attendance pages

---

## `database/database.py`

Responsible for database operations.

It handles:

* Student records
* Face embeddings
* Movement logs
* Attendance data

Example tables:

```text
students
face_embeddings
movement_logs
attendance
```

---

## `face_recognition/encoder.py`

Responsible for generating facial embeddings.

The main pipeline is:

```text
Image
  ↓
DeepFace
  ↓
FaceNet
  ↓
Embedding
```

---

## `face_recognition/recognizer.py`

Responsible for:

* Face detection
* Face embedding generation
* Cosine similarity
* Finding the best student match

---

## `face_recognition/live_recognition.py`

Responsible for real-time webcam processing.

It:

1. Receives webcam frames
2. Converts frames into NumPy arrays
3. Detects faces
4. Recognizes faces
5. Draws bounding boxes
6. Displays student names
7. Returns the processed frame

---

## `data/faces/`

Stores captured face images during student registration.

Example:

```text
data/
└── faces/
    ├── 2026CSE001_xxxxx.jpg
    ├── 2026CSE002_xxxxx.jpg
    └── 2026CSE003_xxxxx.jpg
```

---

## `data/attendance.db`

SQLite database containing system data.

---

# 🗄️ Database Design

## Students

```text
students
--------------------------------
id
student_id
name
department
created_at
```

Example:

```text
1 | 2026CSE001 | Mrigaank Sharma | Computer Science
```

---

## Face Embeddings

```text
face_embeddings
--------------------------------
id
student_id
embedding
created_at
```

The embedding is stored as serialized numerical data.

---

## Movement Logs

Future table:

```text
movement_logs
--------------------------------
id
student_id
location
action
confidence
timestamp
```

Example:

```text
1 | 2026CSE001 | Main Gate | ENTRY | 0.91 | 2026-09-08 09:10
```

---

# ⚙️ Installation

## 1. Clone the Repository

```bash
git clone <repository-url>
cd AI_face_attendance
```

---

## 2. Create Virtual Environment

```bash
python -m venv myvenv
```

Activate it on Windows:

```bash
myvenv\Scripts\activate
```

---

## 3. Install Dependencies

```bash
pip install -r requirements.txt
```

If installing manually:

```bash
pip install streamlit
pip install deepface
pip install opencv-python
pip install numpy
pip install pillow
pip install streamlit-webrtc
pip install av
pip install pandas
pip install openpyxl
pip install plotly
```

---

# ▶️ Running the Application

Activate the virtual environment:

```bash
myvenv\Scripts\activate
```

Run Streamlit:

```bash
streamlit run app.py
```

The application will open in the browser.

Usually:

```text
http://localhost:8501
```

---

# 📷 Using Live Face Recognition

### Step 1 — Register a Student

Open:

```text
Register Student
```

Enter:

```text
Student ID
Full Name
Department
```

Then capture the student's face.

---

### Step 2 — Generate Embedding

The system processes the captured image through:

```text
DeepFace → FaceNet → Embedding
```

The embedding is stored in SQLite.

---

### Step 3 — Open Live Recognition

Navigate to:

```text
Live Face Recognition
```

Allow browser camera permissions.

The webcam will start streaming.

---

### Step 4 — Recognition

When a registered student appears:

```text
┌────────────────────┐
│    Face Detected   │
│                    │
└────────────────────┘
     Mrigaank (0.87)
```

The name and similarity score are displayed.

For an unrecognized person:

```text
Unknown
```

---

# 🔐 Recognition Threshold

The project uses a similarity threshold to determine whether a face should be recognized.

Conceptually:

```python
if similarity >= threshold:
    student = recognized_student
else:
    student = "Unknown"
```

The threshold can be tuned based on:

* Camera quality
* Lighting
* Distance
* Face angle
* Recognition accuracy
* Number of registered students

---

# ⚡ Performance Considerations

Real-time face recognition is computationally expensive.

Processing every single webcam frame through DeepFace can cause:

* High CPU usage
* Low FPS
* Increased latency

Therefore, future optimization will include:

```text
Webcam
   ↓
Frame Skipping
   ↓
Face Detection
   ↓
Recognition every N frames
   ↓
Reuse previous result
```

Possible optimizations:

* Process every 3–5 frames
* Resize frames
* Cache registered embeddings
* Detect faces separately from recognition
* Use GPU acceleration when available
* Avoid recalculating embeddings unnecessarily

---

# 🖥️ Hardware Requirements

A modern CPU is sufficient for development and testing.

Recommended:

```text
CPU       : Intel Core i5 / Ryzen 5 or better
RAM       : 8 GB minimum
Recommended RAM : 16 GB
Storage   : At least 5–10 GB free
Camera    : Built-in webcam or USB webcam
OS        : Windows / Linux / macOS
Python    : 3.10+
```

A dedicated NVIDIA GPU can significantly improve deep-learning performance, but the initial version can run using CPU.

---

# 🔒 Privacy & Security

Face recognition involves biometric information, so the system should be deployed responsibly.

Important considerations:

* Obtain user consent before registration
* Restrict database access
* Do not expose facial embeddings publicly
* Secure stored student information
* Use authentication for administrative features
* Delete data when it is no longer required
* Follow applicable privacy and institutional policies

---

# 🧪 Testing

Testing will be performed at multiple levels.

## Unit Testing

Test:

* Database functions
* Embedding generation
* Similarity calculation
* Recognition threshold

## Integration Testing

Test:

```text
Camera
 ↓
Face Detection
 ↓
Embedding
 ↓
Recognition
 ↓
Database
```

## Real-World Testing

Different conditions should be tested:

* Bright lighting
* Low lighting
* Different face angles
* Different distances
* Multiple people
* Unknown people
* Partial face visibility
* Different cameras

---

# 📊 Future System Workflow

The complete planned system will work like:

```text
                    Camera
                       │
                       ▼
                Face Detection
                       │
                       ▼
                Face Recognition
                       │
             ┌─────────┴─────────┐
             │                   │
        Registered             Unknown
             │
             ▼
       Student Identity
             │
             ▼
      Location Detection
             │
             ▼
       Entry / Exit Logic
             │
             ▼
       Attendance System
             │
             ▼
          SQLite
             │
             ▼
         Dashboard
             │
       ┌─────┴─────┐
       ▼           ▼
    Analytics     Excel
```

---

# 🗺️ Development Roadmap

## Phase 1 — Face Recognition

* [x] Streamlit setup
* [x] SQLite setup
* [x] Student registration
* [x] Face embedding generation
* [x] DeepFace integration
* [x] FaceNet integration
* [x] Webcam integration
* [x] Face detection
* [x] Face recognition
* [x] Bounding boxes
* [x] Student name display
* [ ] Recognition performance optimization

---

## Phase 2 — Attendance

* [ ] Attendance table
* [ ] Automatic attendance
* [ ] Duplicate prevention
* [ ] Daily attendance
* [ ] Attendance history
* [ ] Attendance percentage

---

## Phase 3 — Movement Tracking

* [ ] Entry detection
* [ ] Exit detection
* [ ] Location management
* [ ] Movement history
* [ ] Currently-inside calculation

---

## Phase 4 — Dashboard

* [ ] Student statistics
* [ ] Attendance statistics
* [ ] Movement statistics
* [ ] Location statistics
* [ ] Plotly charts
* [ ] Daily/weekly/monthly analytics

---

## Phase 5 — Reporting

* [ ] Excel export
* [ ] CSV export
* [ ] Attendance reports
* [ ] Student-wise reports
* [ ] Location-wise reports

---

## Phase 6 — Security & Deployment

* [ ] Admin authentication
* [ ] Guest access
* [ ] Database security
* [ ] Privacy controls
* [ ] Production deployment
* [ ] Multi-camera support

---

# 🧰 Troubleshooting

## OpenCV Haar Cascade Error

If OpenCV gives an error related to:

```text
haarcascade_frontalface_default.xml
```

Try reinstalling OpenCV:

```bash
pip uninstall opencv-python opencv-contrib-python opencv-python-headless -y
```

Then:

```bash
pip cache purge
pip install opencv-python==4.10.0.84
```

---

## Camera Not Opening

Check that:

1. Browser camera permission is enabled
2. Another application is not using the camera
3. The correct camera is selected
4. The application is running through Streamlit
5. Browser permissions allow `localhost` to access the camera

---

## Face Not Recognized

Possible causes:

* Poor lighting
* Face too far from camera
* Face angle is too large
* Poor registration image
* Incorrect threshold
* Multiple faces overlapping

Try registering a clearer face image.

---

## Recognition Is Slow

DeepFace recognition is computationally expensive.

Possible solutions:

```text
Reduce resolution
      ↓
Skip frames
      ↓
Cache embeddings
      ↓
Recognize periodically
      ↓
Use GPU if available
```

---

# 📦 Requirements

A typical `requirements.txt`:

```text
streamlit
deepface
opencv-python==4.10.0.84
numpy
pillow
streamlit-webrtc
av
pandas
openpyxl
plotly
```

---

# 🎯 Project Objective

The ultimate goal of this project is to create an intelligent campus monitoring system that combines:

```text
Computer Vision
        +
Face Recognition
        +
Real-Time Video
        +
Database Management
        +
Attendance
        +
Movement Tracking
        +
Analytics
```

The system starts with a simple objective:

> **Recognize a registered student through a live camera and display their name on their face.**

It will then gradually evolve into a complete automated attendance and campus movement monitoring platform.

---

# 👨‍💻 Author

**Mrigaank Sharma**

B.Tech Computer Science Engineering

---

# 📜 License

This project is intended for educational and research purposes.

Add an appropriate open-source license before publicly distributing the project.
