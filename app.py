# Simple SHL Assessment Recommendation Engine

assessments = [
    {
        "name": "Verify Numerical Reasoning",
        "skills": ["Numerical Reasoning", "Problem Solving"],
        "job_levels": ["Entry", "Mid"],
        "duration": 36
    },
    {
        "name": "Verify Verbal Reasoning",
        "skills": ["Communication", "Critical Thinking"],
        "job_levels": ["Entry", "Mid"],
        "duration": 24
    },
    {
        "name": "Verify Coding",
        "skills": ["Python", "SQL", "Programming"],
        "job_levels": ["Entry", "Mid", "Senior"],
        "duration": 60
    },
    {
        "name": "Occupational Personality Questionnaire (OPQ)",
        "skills": ["Personality", "Behavior"],
        "job_levels": ["Entry", "Mid", "Senior"],
        "duration": 25
    }
]

def recommend_assessments(job_level, required_skills):
    recommendations = []
    for assessment in assessments:
        score = 0
        skill_matches = set(required_skills).intersection(set(assessment["skills"]))
        score += len(skill_matches) * 2
        if job_level in assessment["job_levels"]:
            score += 1
        if score > 0:
            recommendations.append({
                "assessment": assessment["name"],
                "score": score,
                "reason": f"Matches skills {list(skill_matches)} and job level {job_level}"
            })
    recommendations.sort(key=lambda x: x["score"], reverse=True)
    return recommendations

if __name__ == "__main__":
    job_level = "Entry"
    required_skills = ["Python", "SQL", "Problem Solving"]
    results = recommend_assessments(job_level, required_skills)
    print("Recommended Assessments:\n")
    for r in results:
        print(f"- {r['assessment']} (Score: {r['score']})")
        print(f"  Reason: {r['reason']}\n")