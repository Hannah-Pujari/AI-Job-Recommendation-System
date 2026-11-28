
from resume_parser import extract_skills


sample_resume = """
Computer Engineering Student

Technical Skills:
Python, HTML, CSS, JS, Java, SQL and Git.

Knowledge:
ML, Fast API, Pandas, NumPy,
Microsoft Excel, React.js and OOP.

I have studied structured query language
and object-oriented programming.
"""


skills = extract_skills(sample_resume)

print("Extracted Skills:")

for skill in skills:
    print("-", skill)

print("\nTotal Skills Found:", len(skills))
