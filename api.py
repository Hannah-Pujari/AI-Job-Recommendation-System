
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel, Field
from typing import List

from database import (
    create_tables,
    save_candidate,
    get_jobs,
    get_recommendations,
    save_recommendation,
    get_candidate
)

from recommender import recommend_jobs


app = FastAPI(
    title="AI Job Recommendation System",
    version="1.0.0"
)

create_tables()


class CandidateInput(BaseModel):
    name: str = Field(min_length=1, max_length=100)
    skills: List[str] = Field(min_length=1)
    preferred_location: str = "Any"
    experience_level: str = "Beginner"
    preferred_job_type: str = "Any"


@app.get("/")
def home():
    return {
        "message": "AI Job Recommendation API is running"
    }


@app.get("/health")
def health():
    return {"status": "ok"}


@app.get("/jobs")
def all_jobs():

    jobs = get_jobs()

    return [
        {
            "job_id": job[0],
            "title": job[1],
            "company": job[2],
            "location": job[3],
            "required_skills": job[4].split(", ") if job[4] else [],
            "description": job[5],
            "job_type": job[6],
            "experience_level": job[7]
        }
        for job in jobs
    ]


@app.post("/recommend")
def get_job_recommendations(candidate: CandidateInput):

    name = candidate.name.strip()

    if not name:
        raise HTTPException(
            status_code=400,
            detail="Please enter your name."
        )

    clean_skills = [
        skill.strip()
        for skill in candidate.skills
        if skill.strip()
    ]

    if not clean_skills:
        raise HTTPException(
            status_code=400,
            detail="Please select at least one skill."
        )

    candidate_id = save_candidate(
        name,
        clean_skills,
        candidate.preferred_location,
        candidate.experience_level,
        candidate.preferred_job_type
    )

    results = recommend_jobs(
        clean_skills,
        candidate.preferred_location,
        candidate.experience_level,
        candidate.preferred_job_type
    )

    for job in results:

        save_recommendation(
            candidate_id,
            job["job_id"],
            job["skill_match_percentage"],
            job["overall_score"]
        )

    return {
        "candidate_id": candidate_id,
        "candidate_name": name,
        "total_recommendations": len(results),
        "recommendations": results
    }


@app.get("/recommendations/{candidate_id}")
def recommendation_history(candidate_id: int):

    candidate = get_candidate(candidate_id)

    if not candidate:
        raise HTTPException(
            status_code=404,
            detail="Candidate not found."
        )

    history = get_recommendations(candidate_id)

    return [
        {
            "title": row[0],
            "company": row[1],
            "location": row[2],
            "skill_match_percentage": row[3],
            "overall_score": row[4]
        }
        for row in history
    ]
