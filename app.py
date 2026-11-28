
import streamlit as st
import requests

from api_client import (
    get_all_jobs,
    get_recommendations,
    get_candidate_history
)

from resume_parser import (
    extract_text_from_pdf,
    extract_skills
)


st.set_page_config(
    page_title="AI Job Recommendation System",
    page_icon="💼",
    layout="wide"
)


st.title("💼 AI Job Recommendation System")

st.write(
    "Find suitable job opportunities based on your skills, "
    "experience and preferences."
)


# Backend status
with st.sidebar:

    st.header("Backend Status")

    try:
        available_jobs = get_all_jobs()

        st.success(
            f"API Connected | {len(available_jobs)} jobs available"
        )

    except requests.exceptions.RequestException:

        st.error("Backend is not running.")

        st.code(
            "python -m uvicorn api:app --reload"
        )

        st.stop()


# Candidate profile
st.header("1. Candidate Profile")

name = st.text_input("Enter your name")


# Resume upload
st.subheader("Upload Resume")

uploaded_pdf = st.file_uploader(
    "Upload your resume in PDF format",
    type=["pdf"]
)


if "resume_skills" not in st.session_state:
    st.session_state.resume_skills = []


if uploaded_pdf is not None:

    try:

        resume_text = extract_text_from_pdf(uploaded_pdf)

        detected_skills = extract_skills(resume_text)

        st.session_state.resume_skills = detected_skills

        if detected_skills:

            st.success("Skills detected successfully!")

            st.write(", ".join(detected_skills))

        else:

            st.warning(
                "No supported skills detected. "
                "Please select your skills manually."
            )

    except Exception as error:

        st.error(f"Resume reading failed: {error}")


# Skill selection
st.subheader("Your Skills")

skill_options = [
    "Python",
    "HTML",
    "CSS",
    "JavaScript",
    "Java",
    "SQL",
    "Git",
    "FastAPI",
    "Machine Learning",
    "Pandas",
    "NumPy",
    "Excel",
    "React",
    "OOP"
]


selected_skills = st.multiselect(
    "Select your skills",
    skill_options,
    default=st.session_state.resume_skills
)


# Preferences
st.subheader("Your Preferences")

col1, col2, col3 = st.columns(3)


with col1:

    location = st.selectbox(
        "Preferred Location",
        ["Any", "Mumbai", "Pune", "Bangalore", "Remote"]
    )


with col2:

    experience = st.selectbox(
        "Experience Level",
        ["Beginner", "Intermediate", "Advanced"]
    )


with col3:

    job_type = st.selectbox(
        "Preferred Job Type",
        ["Any", "Internship", "Full-time"]
    )


# Recommendation button
if st.button("Find Matching Jobs", type="primary"):

    if not name.strip():

        st.warning("Please enter your name.")

    elif not selected_skills:

        st.warning("Please select at least one skill.")

    else:

        try:

            result = get_recommendations(
                name,
                selected_skills,
                location,
                experience,
                job_type
            )

            st.session_state.candidate_id = result["candidate_id"]

            st.session_state.result = result

        except requests.exceptions.RequestException as error:

            st.error(f"Recommendation error: {error}")


# Display recommendations
if "result" in st.session_state:

    result = st.session_state.result

    st.divider()

    st.header("2. Recommended Jobs")

    st.info(
        "Ranking weights: Skills 60%, Location 20%, "
        "Experience 10%, Job Type 10%."
    )

    st.write(
        f"Total recommendations: {result['total_recommendations']}"
    )

    if not result["recommendations"]:

        st.warning(
            "No jobs found for your selected location. "
            "Try selecting Any."
        )

    for job in result["recommendations"]:

        with st.container(border=True):

            left, right = st.columns([3, 1])

            with left:

                st.subheader(job["title"])

                st.write(
                    f"{job['company']} | "
                    f"{job['location']} | "
                    f"{job['job_type']}"
                )

                st.write(job["description"])

                st.write(
                    "Matching Skills: "
                    + (
                        ", ".join(job["matching_skills"])
                        if job["matching_skills"]
                        else "None"
                    )
                )

                st.write(
                    "Skills to Learn: "
                    + (
                        ", ".join(job["missing_skills"])
                        if job["missing_skills"]
                        else "None"
                    )
                )

                with st.expander("View Score Breakdown"):

                    st.write(
                        f"Skill Match: {job['skill_match_percentage']}%"
                    )

                    st.write(
                        f"Location Score: {job['location_score']}%"
                    )

                    st.write(
                        f"Experience Score: {job['experience_score']}%"
                    )

                    st.write(
                        f"Job Type Score: {job['job_type_score']}%"
                    )

            with right:

                st.metric(
                    "Overall Match",
                    f"{job['overall_score']}%"
                )

                st.progress(
                    min(100, int(job["overall_score"]))
                )


    # Recommendation history
    st.header("3. Recommendation History")

    try:

        history = get_candidate_history(
            st.session_state.candidate_id
        )

        if history:

            st.dataframe(
                history,
                use_container_width=True
            )

        else:

            st.write("No recommendation history available.")

    except requests.exceptions.RequestException as error:

        st.warning(f"Could not load history: {error}")


# Browse jobs
with st.expander("Browse All Available Jobs"):

    try:

        st.dataframe(
            get_all_jobs(),
            use_container_width=True
        )

    except requests.exceptions.RequestException:

        st.warning("Could not load available jobs.")
