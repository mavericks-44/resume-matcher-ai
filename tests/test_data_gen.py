from matcher.data_gen import generate, write_dataset


def test_same_seed_gives_identical_files(tmp_path):
    write_dataset(tmp_path / "a")
    write_dataset(tmp_path / "b")
    for name in ["candidates", "jobs", "outcomes"]:
        a = (tmp_path / "a" / f"{name}.jsonl").read_bytes()
        b = (tmp_path / "b" / f"{name}.jsonl").read_bytes()
        assert a == b


def test_row_counts():
    data = generate()
    assert len(data["candidates"]) == 300
    assert len(data["jobs"]) == 60
    assert len(data["outcomes"]) == 1200


def test_no_application_before_job_was_posted():
    data = generate()
    created = {j["job_id"]: j["created_at"] for j in data["jobs"]}
    assert all(o["applied_at"] >= created[o["job_id"]] for o in data["outcomes"])