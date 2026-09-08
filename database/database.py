import sqlite3
import os

DATABASE_PATH = "data/attendance.db"


def get_connection():
    os.makedirs("data", exist_ok=True)
    return sqlite3.connect(DATABASE_PATH)


def initialize_database():
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS students (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id TEXT UNIQUE NOT NULL,
            name TEXT NOT NULL,
            department TEXT,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS movement_logs (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id TEXT NOT NULL,
            location TEXT NOT NULL,
            action TEXT NOT NULL,
            confidence REAL,
            timestamp TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    cursor.execute("""
    CREATE TABLE IF NOT EXISTS face_embeddings (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        student_id TEXT NOT NULL,
        embedding TEXT NOT NULL,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    )
""")

    conn.commit()
    conn.close()


def add_student(student_id, name, department):
    conn = get_connection()
    cursor = conn.cursor()

    try:
        cursor.execute("""
            INSERT INTO students (student_id, name, department)
            VALUES (?, ?, ?)
        """, (student_id, name, department))

        conn.commit()
        return True

    except sqlite3.IntegrityError:
        return False

    finally:
        conn.close()


def get_students():
    conn = get_connection()

    cursor = conn.cursor()

    cursor.execute("""
        SELECT id, student_id, name, department, created_at
        FROM students
        ORDER BY id DESC
    """)

    students = cursor.fetchall()

    conn.close()

    return students


def add_face_embedding(student_id, embedding):
    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        CREATE TABLE IF NOT EXISTS face_embeddings (
            id INTEGER PRIMARY KEY AUTOINCREMENT,
            student_id TEXT NOT NULL,
            embedding TEXT NOT NULL,
            created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
        )
    """)

    import json

    cursor.execute("""
        INSERT INTO face_embeddings (student_id, embedding)
        VALUES (?, ?)
    """, (
        student_id,
        json.dumps(embedding)
    ))

    conn.commit()
    conn.close()


def get_face_embeddings():
    import json

    conn = get_connection()
    cursor = conn.cursor()

    cursor.execute("""
        SELECT student_id, embedding
        FROM face_embeddings
    """)

    rows = cursor.fetchall()
    conn.close()

    results = []

    for student_id, embedding in rows:
        results.append(
            (student_id, json.loads(embedding))
        )

    return results