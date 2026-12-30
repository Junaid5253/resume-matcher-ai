
import json
import random
from datetime import datetime, timedelta
from pathlib import Path


# --------------------------------------------------
# PROJECT CONFIGURATION
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parents[2]
OUTPUT_DIR = BASE_DIR / "data" / "synthetic"

# Fixed six-month date range.
START_DATE = datetime(2026, 1, 1)
END_DATE = datetime(2026, 6, 30)


# --------------------------------------------------
# SAMPLE DATA
# --------------------------------------------------

CITIES = [
    "Islamabad",
    "Lahore",
    "Karachi",
    "Rawalpindi",
    "Peshawar",
    "Faisalabad",
    "Multan",
    "Quetta",
    "Sialkot",
    "Gujranwala",
]

SKILLS = [
    "Python",
    "SQL",
    "Machine Learning",
    "Deep Learning",
    "Data Analysis",
    "Pandas",
    "NumPy",
    "Scikit-learn",
    "TensorFlow",
    "PyTorch",
    "Excel",
    "Power BI",
    "Tableau",
    "Java",
    "JavaScript",
    "React",
    "Node.js",
    "FastAPI",
    "Django",
    "Flask",
    "HTML",
    "CSS",
    "Git",
    "Docker",
    "AWS",
    "MongoDB",
    "PostgreSQL",
    "Statistics",
    "NLP",
    "Computer Vision",
]

SKILL_ALIASES = {
    "Python": ["Python", "python", "python "],
    "SQL": ["SQL", "sql", "Sql "],
    "Machine Learning": [
        "Machine Learning",
        "machine learning",
        "ML",
    ],
    "Node.js": ["Node.js", "NodeJS", "node.js"],
    "Scikit-learn": [
        "Scikit-learn",
        "sklearn",
        "scikit learn",
    ],
    "JavaScript": ["JavaScript", "javascript", "JS"],
    "Power BI": ["Power BI", "power bi", "PowerBI"],
    "PostgreSQL": ["PostgreSQL", "Postgres", "postgresql"],
}

JOB_TITLES = [
    "Data Analyst",
    "Data Scientist",
    "Machine Learning Engineer",
    "AI Engineer",
    "Python Developer",
    "Backend Developer",
    "Frontend Developer",
    "Full Stack Developer",
    "NLP Engineer",
    "Computer Vision Engineer",
    "Business Intelligence Analyst",
    "Software Engineer",
    "Database Developer",
    "Research Assistant",
    "Junior Data Scientist",
]


# --------------------------------------------------
# HELPER FUNCTIONS
# --------------------------------------------------


def random_date(rng, start_date, end_date):
    """Generate a random timestamp within the specified range."""

    total_seconds = int(
        (end_date - start_date).total_seconds()
    )

    random_seconds = rng.randint(0, total_seconds)

    result = start_date + timedelta(
        seconds=random_seconds
    )

    return result.isoformat(timespec="seconds")

def get_messy_skill(skill, rng):
    """Return a skill with realistic casing or alias variations."""

    variations = SKILL_ALIASES.get(skill, [skill])

    return rng.choice(variations)


def generate_skills(rng, minimum=1, maximum=8):
    """Generate a list of skills with realistic variations."""

    number_of_skills = rng.randint(minimum, maximum)

    selected_skills = rng.sample(
        SKILLS,
        min(number_of_skills, len(SKILLS))
    )

    return [
        get_messy_skill(skill, rng)
        for skill in selected_skills
    ]


# --------------------------------------------------
# CANDIDATE GENERATOR
# --------------------------------------------------

def generate_candidates(rng):
    """Generate 300 synthetic candidate profiles."""

    candidates = []

    for i in range(1, 301):

        candidate_id = f"C{i:03d}"

        city = rng.choice(CITIES)

        # Include fresh graduates and experienced candidates.
        years_exp = rng.choices(
            population=[0, 1, 2, 3, 4, 5, 6, 7, 8, 10],
            weights=[25, 15, 15, 12, 10, 8, 5, 4, 3, 3],
            k=1
        )[0]

        if years_exp == 0:
            raw_skills = generate_skills(rng, 1, 4)
        else:
            raw_skills = generate_skills(rng, 3, 8)

        skill_text = ", ".join(raw_skills)

        resume_text = (
            f"Candidate {candidate_id} is based in {city}. "
            f"Has {years_exp} years of professional experience. "
            f"Skills include {skill_text}. "
            f"Interested in technology and professional development."
        )

        candidates.append({
            "candidate_id": candidate_id,
            "city": city,
            "years_exp": years_exp,
            "raw_skills": raw_skills,
            "resume_text": resume_text,
        })

    return candidates


# --------------------------------------------------
# JOB GENERATOR
# --------------------------------------------------

def generate_jobs(rng):
    """Generate 60 synthetic job postings."""

    jobs = []

    for i in range(1, 61):

        job_id = f"J{i:03d}"

        title = rng.choice(JOB_TITLES)

        required_skills = generate_skills(
            rng,
            minimum=3,
            maximum=6
        )

        preferred_skills = generate_skills(
            rng,
            minimum=1,
            maximum=4
        )

        created_at = random_date(
            rng,
            START_DATE,
            END_DATE
        )

        jobs.append({
            "job_id": job_id,
            "title": title,
            "required_skills": required_skills,
            "preferred_skills": preferred_skills,
            "created_at": created_at,
        })

    return jobs


# --------------------------------------------------
# APPLICATION OUTCOME GENERATOR
# --------------------------------------------------

def generate_applications(rng, candidates, jobs):
    """Generate 1,200 candidate-job application outcomes."""

    applications = []

    # Create every possible candidate-job combination.
    all_combinations = [
        (candidate["candidate_id"], job["job_id"])
        for candidate in candidates
        for job in jobs
    ]

    # Select 1,200 unique application combinations.
    selected_combinations = rng.sample(
        all_combinations,
        1200
    )

    for candidate_id, job_id in selected_combinations:

        job_created_at = datetime.fromisoformat(
            next(
                job["created_at"]
                for job in jobs
                if job["job_id"] == job_id
            )
        )

        applied_at = random_date(
            rng,
            job_created_at,
            END_DATE
        )

        # Generate a binary application outcome.
        shortlisted = rng.choices(
            population=[0, 1],
            weights=[70, 30],
            k=1
        )[0]

        applications.append({
            "candidate_id": candidate_id,
            "job_id": job_id,
            "applied_at": applied_at,
            "shortlisted": shortlisted,
        })

    return applications


# --------------------------------------------------
# MAIN DATASET GENERATOR
# --------------------------------------------------

def generate_dataset(seed=42):
    """
    Generate all synthetic datasets.

    Using the same seed produces identical results.
    """

    rng = random.Random(seed)

    candidates = generate_candidates(rng)

    jobs = generate_jobs(rng)

    applications = generate_applications(
        rng,
        candidates,
        jobs
    )

    return {
        "candidates": candidates,
        "jobs": jobs,
        "applications": applications,
    }


# --------------------------------------------------
# SAVE DATASETS AS JSONL
# --------------------------------------------------

def save_jsonl(records, filename):
    """Save records as deterministic JSON Lines."""

    OUTPUT_DIR.mkdir(
        parents=True,
        exist_ok=True
    )

    file_path = OUTPUT_DIR / filename

    with file_path.open(
        "w",
        encoding="utf-8",
        newline="\n"
    ) as file:

        for record in records:

            line = json.dumps(
                record,
                sort_keys=True,
                ensure_ascii=False,
                separators=(",", ":")
            )

            file.write(line + "\n")

    return file_path


# --------------------------------------------------
# MAIN EXECUTION
# --------------------------------------------------

if __name__ == "__main__":

    dataset = generate_dataset(seed=42)

    candidates = dataset["candidates"]
    jobs = dataset["jobs"]
    applications = dataset["applications"]

    candidate_file = save_jsonl(
        candidates,
        "candidates.jsonl"
    )

    job_file = save_jsonl(
        jobs,
        "jobs.jsonl"
    )

    application_file = save_jsonl(
        applications,
        "applications.jsonl"
    )

    print("\nSYNTHETIC DATASET GENERATION COMPLETE")
    print("-------------------------------------")

    print(f"Candidates: {len(candidates)}")
    print(f"Job postings: {len(jobs)}")
    print(f"Applications: {len(applications)}")

    print("\nGenerated files:")

    print(candidate_file)
    print(job_file)
    print(application_file)

    print("\nDataset generation successful!")
