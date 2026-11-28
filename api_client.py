
import requests

BASE_URL = "http://127.0.0.1:8000"


def get_all_jobs():

    response = requests.get(
        f"{BASE_URL}/jobs",
        timeout=10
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
        timeout=30
    )

    response.raise_for_status()

    return response.json()


def get_candidate_history(candidate_id):

    response = requests.get(
        f"{BASE_URL}/recommendations/{candidate_id}",
        timeout=10
    )

    response.raise_for_status()

    return response.json()
