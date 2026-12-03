import json

import pytest
from claim_reader import (
    read_claims_eager,
    read_claims_in_batches,
    read_claims_lazy,
)


@pytest.fixture
def claims_file(tmp_path):
    file_path = tmp_path / "claims.jsonl"

    with file_path.open("w", encoding="utf-8") as file:
        for claim_id in range(1, 6):
            claim = {
                "claim_id": claim_id,
                "country": "IT",
                "amount": 100.0,
            }
            file.write(json.dumps(claim) + "\n")

    return file_path


def test_read_claims_eager(claims_file):
    claims = read_claims_eager(claims_file)

    assert len(claims) == 5
    assert [c["claim_id"] for c in claims] == [1, 2, 3, 4, 5]


def test_read_claims_lazy(claims_file):
    claims = list(read_claims_lazy(claims_file))

    assert claims == read_claims_eager(claims_file)


@pytest.mark.parametrize(
    "batch_size, expected_sizes",
    [
        (1, [1, 1, 1, 1, 1]),
        (2, [2, 2, 1]),
        (3, [3, 2]),
        (5, [5]),
        (10, [5]),
    ],
)
def test_batch_sizes(claims_file, batch_size, expected_sizes):
    batches = list(read_claims_in_batches(claims_file, batch_size))

    assert [len(batch) for batch in batches] == expected_sizes

    records = [claim for batch in batches for claim in batch]

    assert records == read_claims_eager(claims_file)


@pytest.mark.parametrize("batch_size", [0, -1])
def test_invalid_batch_size(claims_file, batch_size):
    with pytest.raises(ValueError):
        list(read_claims_in_batches(claims_file, batch_size))


def test_empty_file(tmp_path):
    file_path = tmp_path / "empty.jsonl"
    file_path.touch()

    assert read_claims_eager(file_path) == []
    assert list(read_claims_lazy(file_path)) == []
    assert list(read_claims_in_batches(file_path, 2)) == []


def test_batch_isolation(claims_file):
    batches = list(read_claims_in_batches(claims_file, 2))

    assert batches[0] is not batches[1]
    assert batches[1] is not batches[2]

    batches[1].clear()

    assert len(batches[0]) == 2
    assert len(batches[2]) == 1
