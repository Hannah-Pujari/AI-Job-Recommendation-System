
import sqlite3
from pathlib import Path

DB_PATH = Path(__file__).with_name("job_recommendation.db")


def connect_db():
    connection = sqlite3.connect(DB_PATH)
    connection.execute("PRAGMA foreign_keys = ON")
    return connection


def add_column_if_missing(cursor, table, column, definition):
    columns = [
        row[1]
        for row in cursor.execute(
            f"PRAGMA table_info({table})"
        ).fetchall()
    ]

    if column not in columns:
        cursor.execute(
            f"ALTER TABLE {table} ADD COLUMN {column} {definition}"
        )


def create_tables():
    with connect_db() as conn:
        cur = conn.cursor()

        cur.execute("""
            CREATE TABLE IF NOT EXISTS candidates (
                candidate_id INTEGER PRIMARY KEY AUTOINCREMENT,
                name TEXT NOT NULL,
                skills TEXT NOT NULL,
                preferred_location TEXT DEFAULT 'Any'
            )
        """)

        cur.execute("""
            CREATE TABLE IF NOT EXISTS jobs (
                job_id INTEGER PRIMARY KEY AUTOINCREMENT,
                title TEXT NOT NULL,
                company TEXT NOT NULL,
                location TEXT NOT NULL,
                required_skills TEXT NOT NULL,
                description TEXT DEFAULT ''
            )
        """)

        cur.execute("""
            CREATE TABLE IF NOT EXISTS recommendations (
                recommendation_id INTEGER PRIMARY KEY AUTOINCREMENT,
                candidate_id INTEGER NOT NULL,
                job_id INTEGER NOT NULL,
                match_percentage REAL DEFAULT 0,
                FOREIGN KEY(candidate_id)
                    REFERENCES candidates(candidate_id),
                FOREIGN KEY(job_id)
                    REFERENCES jobs(job_id)
            )
        """)

        # Add new columns without deleting existing records.
        add_column_if_missing(
            cur, "candidates", "experience_level",
            "TEXT DEFAULT 'Beginner'"
        )

        add_column_if_missing(
            cur, "candidates", "preferred_job_type",
            "TEXT DEFAULT 'Any'"
        )

        add_column_if_missing(
            cur, "jobs", "job_type",
            "TEXT DEFAULT 'Internship'"
        )

        add_column_if_missing(
            cur, "jobs", "experience_level",
            "TEXT DEFAULT 'Beginner'"
        )

        add_column_if_missing(
            cur, "recommendations", "overall_score",
            "REAL DEFAULT 0"
        )


def save_candidate(
    name,
    skills,
    preferred_location="Any",
    experience_level="Beginner",
    preferred_job_type="Any"
):
    with connect_db() as conn:
        cur = conn.execute("""
            INSERT INTO candidates (
                name, skills, preferred_location,
                experience_level, preferred_job_type
            )
            VALUES (?, ?, ?, ?, ?)
        """, (
            name.strip(),
            ", ".join(skills),
            preferred_location,
            experience_level,
            preferred_job_type
        ))

        return cur.lastrowid


def get_candidates():
    with connect_db() as conn:
        return conn.execute("""
            SELECT candidate_id, name, skills,
                   preferred_location, experience_level,
                   preferred_job_type
            FROM candidates
            ORDER BY candidate_id DESC
        """).fetchall()


def save_job(
    title,
    company,
    location,
    required_skills,
    description="",
    job_type="Internship",
    experience_level="Beginner"
):
    with connect_db() as conn:
        conn.execute("""
            INSERT INTO jobs (
                title, company, location, required_skills,
                description, job_type, experience_level
            )
            VALUES (?, ?, ?, ?, ?, ?, ?)
        """, (
            title,
            company,
            location,
            ", ".join(required_skills),
            description,
            job_type,
            experience_level
        ))


def upsert_job(job):
    with connect_db() as conn:
        existing = conn.execute("""
            SELECT job_id FROM jobs
            WHERE title = ? AND company = ?
        """, (job["title"], job["company"])).fetchone()

        values = (
            job["location"],
            ", ".join(job["required_skills"]),
            job.get("description", ""),
            job.get("job_type", "Internship"),
            job.get("experience_level", "Beginner")
        )

        if existing:
            conn.execute("""
                UPDATE jobs
                SET location = ?, required_skills = ?,
                    description = ?, job_type = ?,
                    experience_level = ?
                WHERE job_id = ?
            """, values + (existing[0],))
        else:
            conn.execute("""
                INSERT INTO jobs (
                    title, company, location, required_skills,
                    description, job_type, experience_level
                )
                VALUES (?, ?, ?, ?, ?, ?, ?)
            """, (
                job["title"],
                job["company"],
                *values
            ))


def get_jobs():
    with connect_db() as conn:
        return conn.execute("""
            SELECT job_id, title, company, location,
                   required_skills, description,
                   job_type, experience_level
            FROM jobs
            ORDER BY title
        """).fetchall()


def save_recommendation(
    candidate_id,
    job_id,
    match_percentage,
    overall_score=0
):
    with connect_db() as conn:
        conn.execute("""
            INSERT INTO recommendations (
                candidate_id, job_id,
                match_percentage, overall_score
            )
            VALUES (?, ?, ?, ?)
        """, (
            candidate_id,
            job_id,
            match_percentage,
            overall_score
        ))


def get_recommendations(candidate_id):
    with connect_db() as conn:
        return conn.execute("""
            SELECT j.title, j.company, j.location,
                   r.match_percentage, r.overall_score
            FROM recommendations r
            JOIN jobs j ON r.job_id = j.job_id
            WHERE r.candidate_id = ?
            ORDER BY r.recommendation_id DESC
        """, (candidate_id,)).fetchall()


def get_candidate(candidate_id):
    with connect_db() as conn:
        return conn.execute("""
            SELECT candidate_id, name
            FROM candidates
            WHERE candidate_id = ?
        """, (candidate_id,)).fetchone()
