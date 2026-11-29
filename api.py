
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

from database import (
    create_tables,
    save_candidate,
    get_jobs,
    save_recommendation,
    get_candidate
)

from load_jobs import load_jobs
from recommender import recommend_jobs


app = FastAPI(
    title="AI Job Recommendation API",
    description="API for recommending jobs based on candidate skills and preferences",
    version="1.0.0"
)


# Create database tables and load jobs
create_tables()
load_jobs()


# Recommendation request model
class RecommendationRequest(BaseModel):
    name: str
    skills: list[str]
    preferred_location: str = "Any"
    experience_level: str = "Beginner"
    preferred_job_type: str = "Any"


# Home endpoint
@app.get("/")
def home():
    return {
        "message": "AI Job Recommendation API is running!"
    }


# Health check
@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }


# Get all available jobs
@app.get("/jobs")
def list_jobs():
    return get_jobs()


# Generate job recommendations
@app.post("/recommend")
def get_recommendations(request: RecommendationRequest):

    if not request.name.strip():
        raise HTTPException(
            status_code=400,
            detail="Candidate name cannot be empty"
        )

    if not request.skills:
        raise HTTPException(
            status_code=400,
            detail="Please provide at least one skill"
        )

    jobs = get_jobs()

    if not jobs:
        raise HTTPException(
            status_code=404,
            detail="No jobs available in the database"
        )

    candidate_id = save_candidate(
        request.name,
        request.skills,
        request.preferred_location,
        request.experience_level,
        request.preferred_job_type
    )

    recommendations = recommend_jobs(
        request.skills,
        request.preferred_location,
        request.experience_level,
        request.preferred_job_type
    )

    for job in recommendations:
        save_recommendation(
            candidate_id,
            job["id"],
            job["overall_score"]
        )

    return {
        "candidate_id": candidate_id,
        "candidate_name": request.name,
        "total_recommendations": len(recommendations),
        "recommendations": recommendations
    }


# Get candidate recommendation history
@app.get("/recommendations/{candidate_id}")
def candidate_history(candidate_id: int):

    candidate = get_candidate(candidate_id)

    if not candidate:
        raise HTTPException(
            status_code=404,
            detail="Candidate not found"
        )

    return candidate
