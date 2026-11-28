
from skill_analyzer import analyze_skill_gap


def test_skill_gap():

    result = analyze_skill_gap(
        ["Python", "SQL"],
        ["Python", "HTML", "SQL"]
    )

    assert result["match_percentage"] == 66.67

    assert result["matching_skills"] == [
        "python",
        "sql"
    ]

    assert result["missing_skills"] == [
        "html"
    ]
