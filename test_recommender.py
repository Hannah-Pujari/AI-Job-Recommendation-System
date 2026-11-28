
from recommender import recommend_jobs


def test_recommendations_have_score_fields():

    results = recommend_jobs(
        ["Python", "SQL"],
        "Any",
        "Beginner",
        "Any"
    )

    assert results

    assert "overall_score" in results[0]

    assert 0 <= results[0]["overall_score"] <= 100
