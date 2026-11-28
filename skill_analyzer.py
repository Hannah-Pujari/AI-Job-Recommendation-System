
def analyze_skill_gap(candidate_skills, job_skills):

    candidate_skills = {
        skill.strip().lower()
        for skill in candidate_skills
        if skill.strip()
    }

    job_skills = {
        skill.strip().lower()
        for skill in job_skills
        if skill.strip()
    }

    matching_skills = candidate_skills.intersection(job_skills)
    missing_skills = job_skills - candidate_skills

    if job_skills:
        match_percentage = (
            len(matching_skills) / len(job_skills)
        ) * 100
    else:
        match_percentage = 0

    return {
        "matching_skills": sorted(matching_skills),
        "missing_skills": sorted(missing_skills),
        "match_percentage": round(match_percentage, 2)
    }
