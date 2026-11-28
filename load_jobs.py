
import json
from pathlib import Path

from database import create_tables, upsert_job


def load_jobs():
    create_tables()

    jobs_file = Path(__file__).with_name("jobs.json")

    with open(jobs_file, "r", encoding="utf-8") as file:
        jobs = json.load(file)

    for job in jobs:
        upsert_job(job)

    print(f"Successfully loaded or updated {len(jobs)} jobs.")


if __name__ == "__main__":
    load_jobs()
