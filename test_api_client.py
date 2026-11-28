
from api_client import (
    get_all_jobs,
    get_all_candidates,
    get_recommendations,
    get_candidate_history
)


print("TESTING JOBS API")

jobs = get_all_jobs()
print("Total Jobs:", jobs["total_jobs"])


print("\nTESTING CANDIDATES API")

candidates = get_all_candidates()
print("Total Candidates:", candidates["total_candidates"])


print("\nTESTING RECOMMENDATION API")

result = get_recommendations(
    "Test Candidate",
    ["Python", "SQL", "Git"],
    "Any"
)

print("Candidate:", result["candidate_name"])
print("Total Recommendations:", result["total_recommendations"])


print("\nTESTING RECOMMENDATION HISTORY API")

candidate_id = result["candidate_id"]

history = get_candidate_history(candidate_id)

print("Candidate ID:", history["candidate_id"])
print("Total History:", history["total_history"])

print("\nALL API TESTS COMPLETED!")
