
import sys
from pathlib import Path
from datetime import datetime

# Make the src directory importable during testing.
PROJECT_ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(PROJECT_ROOT / "src"))

from matcher import data_gen


def test_reproducibility():
    """Two runs with the same seed must produce identical datasets."""

    run1 = data_gen.generate_dataset(seed=42)
    run2 = data_gen.generate_dataset(seed=42)

    assert run1 == run2


def test_dataset_record_counts():
    """Verify that all datasets contain the required records."""

    dataset = data_gen.generate_dataset(seed=42)

    assert len(dataset["candidates"]) == 300
    assert len(dataset["jobs"]) == 60
    assert len(dataset["applications"]) == 1200


def test_application_pairs_are_unique():
    """Ensure the same candidate-job pair is not duplicated."""

    dataset = data_gen.generate_dataset(seed=42)

    pairs = [
        (app["candidate_id"], app["job_id"])
        for app in dataset["applications"]
    ]

    assert len(pairs) == len(set(pairs))


def test_jsonl_output_is_identical(tmp_path, monkeypatch):
    """Verify byte-identical JSONL output across repeated runs."""

    monkeypatch.setattr(data_gen, "OUTPUT_DIR", tmp_path)

    dataset = data_gen.generate_dataset(seed=42)

    first_file = data_gen.save_jsonl(
        dataset["candidates"],
        "candidates.jsonl"
    )

    first_bytes = first_file.read_bytes()

    # Generate and save the same dataset again.
    dataset_again = data_gen.generate_dataset(seed=42)

    second_file = data_gen.save_jsonl(
        dataset_again["candidates"],
        "candidates.jsonl"
    )

    second_bytes = second_file.read_bytes()

    assert first_bytes == second_bytes


def test_shortlisted_values_are_binary():
    """Shortlisting must only contain 0 or 1."""

    dataset = data_gen.generate_dataset(seed=42)

    for application in dataset["applications"]:
        assert application["shortlisted"] in (0, 1)


def test_application_dates_are_valid():
    """Applications must occur after job creation and within six months."""

    dataset = data_gen.generate_dataset(seed=42)

    job_dates = {
        job["job_id"]: datetime.fromisoformat(job["created_at"])
        for job in dataset["jobs"]
    }

    start_date = datetime(2026, 1, 1)
    end_date = datetime(2026, 6, 30, 23, 59, 59)

    for application in dataset["applications"]:

        applied_at = datetime.fromisoformat(
            application["applied_at"]
        )

        job_created_at = job_dates[application["job_id"]]

        assert start_date <= applied_at <= end_date
        assert applied_at >= job_created_at
