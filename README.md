# Resume Matcher AI

A Python-based Resume–Job Matching System developed as part of the Applied AI & Machine Learning Virtual Internship.

The project aims to build a reproducible recruitment matching pipeline that generates synthetic candidate profiles, job postings, and application outcomes. Future modules will introduce skill normalization, resume parsing, hybrid matching, a FastAPI backend, and AI fairness checks.

## Project Objectives

- Generate reproducible synthetic recruitment datasets.
- Handle inconsistent skill names and formatting.
- Develop a structured resume–job matching pipeline.
- Build an ML-powered candidate ranking system.
- Evaluate fairness, reliability, and system quality.

## Tech Stack

- Python 3.13
- FastAPI
- Pydantic
- Scikit-learn
- Pandas
- NumPy
- Pytest

## Project Structure

```text
resume-matcher-ai/
├── src/
│   └── matcher/
│       ├── __init__.py
│       ├── data_gen.py
│       ├── taxonomy/
│       ├── ranking/
│       ├── safety/
│       └── api/
├── tests/
│   └── test_data_gen.py
├── data/
│   └── synthetic/
│       ├── candidates.jsonl
│       ├── jobs.jsonl
│       └── applications.jsonl
├── requirements.txt
├── .env.example
├── .gitignore
└── README.md
```

## Setup Instructions

### 1. Clone the repository

```bash
git clone YOUR_GITHUB_REPOSITORY_URL
cd resume-matcher-ai
```

### 2. Create and activate a virtual environment

Windows PowerShell:

```powershell
py -3.13 -m venv .venv
.venv\Scripts\Activate.ps1
```

### 3. Install dependencies and run the project

```bash
python -m pip install -r requirements.txt
python src/matcher/data_gen.py
python -m pytest -v
```

## Synthetic Dataset

The generator creates three datasets:

| Dataset | Records | Description |
|---|---:|---|
| Candidates | 300 | Candidate profiles and raw skills |
| Job Postings | 60 | Job titles and required/preferred skills |
| Applications | 1,200 | Candidate-job application outcomes |

All generated datasets use JSONL format.

### Dataset Characteristics

- Fixed random seed for reproducibility.
- Six months of timestamps.
- Mixed skill casing and alternative skill names.
- Fresh graduates and experienced candidates.
- Binary shortlisting outcomes (0 or 1).

## Reproducibility

The dataset generator uses a fixed random seed.

```python
from src.matcher.data_gen import generate_dataset

dataset = generate_dataset(seed=42)
```

Running the generator multiple times with the same seed produces identical datasets.

## Testing

Run the automated tests:

```bash
python -m pytest -v
```

Current tests verify:

- Deterministic dataset generation.
- Required dataset record counts.
- Unique candidate-job application pairs.
- Byte-identical JSONL output.
- Valid binary shortlisting outcomes.

## Development Roadmap

- Week 1: Project setup and synthetic data generation.
- Week 2: SQL features and resume parsing.
- Week 3: Matching engine and FastAPI backend.
- Week 4: Fairness checks and