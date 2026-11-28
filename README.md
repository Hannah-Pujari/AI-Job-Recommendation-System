# AI Job Recommendation System

An AI-powered job recommendation application that analyzes resumes, identifies skill gaps, and recommends suitable job opportunities based on a candidate's skills, location, experience level, and preferred job type.

## Features

- Resume upload and automatic skill extraction from PDF files
- Skill gap analysis
- Personalized job recommendations
- Location-based job filtering
- Experience-level filtering
- Internship and full-time job filtering
- Job match percentage and overall recommendation score
- Candidate recommendation history
- SQLite database for storing candidate and job information

## Technologies Used

- Python
- Streamlit
- FastAPI
- SQLite
- PyMuPDF
- Pandas
- Requests
- Pytest

## Project Structure

```text
AI-Job-Recommendation-System/
│
├── app.py
├── api.py
├── api_client.py
├── database.py
├── recommender.py
├── resume_parser.py
├── skill_analyzer.py
├── jobs.json
├── load_jobs.py
├── requirements.txt
├── .gitignore
│
└── test files
```

## How It Works

1. The candidate uploads a PDF resume.
2. The application extracts relevant skills.
3. The candidate selects preferences such as location and experience level.
4. The recommendation engine compares candidate skills with job requirements.
5. Jobs are ranked using skill matching and preference-based scoring.
6. The application displays matching skills, missing skills, and recommendation scores.

## Installation and Setup

Clone the repository:

```bash
git clone https://github.com/Hannah-Pujari/AI-Job-Recommendation-System.git
```

Move into the project directory:

```bash
cd AI-Job-Recommendation-System
```

Install dependencies:

```bash
python -m pip install -r requirements.txt
```

Load the sample jobs:

```bash
python load_jobs.py
```

Start the backend:

```bash
python -m uvicorn api:app --reload
```

Start the frontend in a separate terminal:

```bash
python -m streamlit run app.py
```

## API Documentation

Once the backend is running, visit:

http://127.0.0.1:8000/docs

## Testing

Run the project tests:

```bash
python -m pytest -q
```

## Future Improvements

- Integration with live job listings
- Advanced NLP-based resume analysis
- Machine learning-based recommendation improvements
- More detailed candidate analytics
- Improved user interface

## Author

Hannah Pujari

Computer Engineering Student

GitHub: https://github.com/Hannah-Pujari
