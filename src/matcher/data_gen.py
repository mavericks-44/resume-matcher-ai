
import json
import random
from datetime import datetime, timedelta
from pathlib import Path

START = datetime(2025, 1, 1)  # fixed date: never use datetime.now()
DAYS = 180
CITIES = ["Karachi", "Lahore", "Islamabad", "Peshawar", "Remote"]
TITLES = ["Backend Developer", "Data Scientist", "Frontend Developer", "ML Engineer"]
SKILLS = {  # clean name -> ways people write it
    "python": ["Python", "python ", "PYTHON"],
    "node.js": ["Node.js", "NodeJS", "node js"],
    "javascript": ["JavaScript", "JS", "javascript"],
    "react": ["React", "ReactJS", "react.js"],
    "sql": ["SQL", "sql ", "Sql"],
    "machine learning": ["Machine Learning", "ML", "machine learning"],
    "docker": ["Docker", "docker", " Docker"],
    "aws": ["AWS", "aws", "Amazon Web Services"],
    "fastapi": ["FastAPI", "fast api", "Fastapi"],
    "scikit-learn": ["scikit-learn", "sklearn", "Scikit Learn"],
}


def generate(seed=42):
    rng = random.Random(seed)
    names = list(SKILLS)
    candidates, jobs, outcomes = [], [], []
    cand_skills = []  # clean skills, used only to decide shortlisting

    for i in range(300):
        fresh = rng.random() < 0.2
        years = 0 if fresh else rng.randint(1, 15)
        skills = rng.sample(names, rng.randint(0, 2) if fresh else rng.randint(3, 7))
        raw = [rng.choice(SKILLS[s]) for s in skills]
        city = rng.choice(CITIES)
        if fresh:
            text = "Fresh graduate looking for a first role."
        else:
            text = f"{years} years of experience. Worked with {', '.join(raw)}."
        cand_skills.append(set(skills))
        candidates.append({
            "candidate_id": f"C{i + 1:04d}", "city": city, "years_exp": years,
            "raw_skills": raw, "resume_text": text,
        })

    job_days = []
    for i in range(60):
        picked = rng.sample(names, 5)
        day = rng.randint(0, 150)
        job_days.append(day)
        jobs.append({
            "job_id": f"J{i + 1:03d}", "title": rng.choice(TITLES),
            "required_skills": picked[:3], "preferred_skills": picked[3:],
            "created_at": (START + timedelta(days=day)).isoformat(),
        })

    # Sampling pair numbers means nobody applies to the same job twice
    for pair in rng.sample(range(300 * 60), 1200):
        c, j = divmod(pair, 60)
        required = jobs[j]["required_skills"]
        overlap = sum(s in cand_skills[c] for s in required) / len(required)
        chance = 0.05 + 0.6 * overlap + 0.02 * min(candidates[c]["years_exp"], 10)
        applied = START + timedelta(
            days=rng.randint(job_days[j], DAYS), minutes=rng.randint(0, 1439))
        outcomes.append({
            "candidate_id": candidates[c]["candidate_id"], "job_id": jobs[j]["job_id"],
            "applied_at": applied.isoformat(), "shortlisted": int(rng.random() < chance),
        })

    return {"candidates": candidates, "jobs": jobs, "outcomes": outcomes}


def write_dataset(out_dir="data/synthetic", seed=42):
    out = Path(out_dir)
    out.mkdir(parents=True, exist_ok=True)
    for name, rows in generate(seed).items():
        # newline="\n" keeps bytes the same on Windows, Mac and Linux
        with open(out / f"{name}.jsonl", "w", encoding="utf-8", newline="\n") as f:
            for row in rows:
                f.write(json.dumps(row) + "\n")


if __name__ == "__main__":
    write_dataset()