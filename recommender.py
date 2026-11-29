
from database import get_jobs


def calculate_experience_score(candidate_level, job_level):

    levels = {
        "Beginner": 1,
        "Intermediate": 2,
        "Advanced": 3
    }

    candidate_score = levels.get(candidate_level, 1)
    job_score = levels.get(job_level, 1)

    if candidate_score >= job_score:
        return 100

    return max(0, 100 - (job_score - candidate_score) * 30)


def recommend_jobs(
    candidate_skills,
    preferred_location="Any",
    experience_level="Beginner",
    preferred_job_type="Any"
):

    stored_jobs = get_jobs()
    recommendations = []

    candidate_skills = {
        skill.strip().lower()
        for skill in candidate_skills
        if skill.strip()
    }

    for job in stored_jobs:

        (
            job_id,
            title,
            company,
            location,
            required_skills_text,
            description,
            job_type,
            job_level
        ) = job

        required_skills = {
            skill.strip().lower()
            for skill in required_skills_text.split(",")
            if skill.strip()
        }

        matching_skills = candidate_skills.intersection(
            required_skills
        )

        missing_skills = required_skills - candidate_skills

        if required_skills:
            skill_score = (
                len(matching_skills) / len(required_skills)
            ) * 100
        else:
            skill_score = 0

        location_matches = (
            preferred_location == "Any"
            or location.lower() == preferred_location.lower()
            or location.lower() == "remote"
        )

        if not location_matches:
            continue

        if (
            preferred_location == "Any"
            or location.lower() == preferred_location.lower()
        ):
            location_score = 100
        else:
            location_score = 80

        experience_score = calculate_experience_score(
            experience_level,
            job_level
        )

        if (
            preferred_job_type == "Any"
            or preferred_job_type == job_type
        ):
            job_type_score = 100
        else:
            job_type_score = 0

        overall_score = (
            skill_score * 0.60
            + location_score * 0.20
            + experience_score * 0.10
            + job_type_score * 0.10
        )

        recommendations.append({
            "id": job_id,
            "job_id": job_id,
            "title": title,
            "company": company,
            "location": location,
            "skills": sorted(required_skills),
            "matching_skills": sorted(matching_skills),
            "missing_skills": sorted(missing_skills),
            "description": description,
            "job_type": job_type,
            "experience_level": job_level,
            "skill_match_percentage": round(skill_score, 2),
            "location_score": location_score,
            "experience_score": experience_score,
            "job_type_score": job_type_score,
            "overall_score": round(overall_score, 2)
        })

    recommendations.sort(
        key=lambda job: (
            job["overall_score"],
            job["skill_match_percentage"]
        ),
        reverse=True
    )

    return recommendations
