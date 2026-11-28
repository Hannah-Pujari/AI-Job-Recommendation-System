
import os
import requests
import streamlit as st

# Use the online Render backend when deployed.
# Use localhost when running the app on your computer.
try:
    BASE_URL = st.secrets["API_BASE_URL"].rstrip("/")
except Exception:
    BASE_URL = os.getenv(
        "API_BASE_URL",
        "http://127.0.0.1:8000"
    ).rstrip("/")


def get_all_jobs():
    response = requests.get(
        f"{BASE_URL}/jobs",
        timeout=30
    )
    response.raise_for_status()
    return response.json()


def get_recommendations(
    name,
    skills,
    location="Any",
    experience_level="Beginner",
    preferred_job_type="Any"
):
    data = {
        "name": name,
        "skills": skills,
        "preferred_location": location,
        "experience_level": experience_level,
        "preferred_job_type": preferred_job_type
    }

    response = requests.post(
        f"{BASE_URL}/recommend",
        json=data,
        timeout=60
    )
    response.raise_for_status()
    return response.json()


def get_candidate_history(candidate_id):
    response = requests.get(
        f"{BASE_URL}/recommendations/{candidate_id}",
        timeout=30
    )
    response.raise_for_status()
    return response.json()
