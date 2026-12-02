import json
import tracemalloc
from collections.abc import Callable, Iterable
from itertools import chain
from pathlib import Path
from statistics import median
from tempfile import TemporaryDirectory
from time import perf_counter

from claim_reader import (
    read_claims_eager,
    read_claims_in_batches,
    read_claims_lazy,
)


def generate_claims_file(
    file_path: Path,
    number_of_claims: int,
) -> None:
    with file_path.open("w", encoding="utf-8") as file:
        for claim_id in range(number_of_claims):
            claim = {
                "claim_id": claim_id,
                "country": "IT",
                "amount": 1500.0,
            }
            file.write(json.dumps(claim) + "\n")


def consume(records: Iterable[dict]) -> int:
    return sum(1 for _ in records)


def measure(
    operation: Callable[[], int],
    expected_count: int,
) -> tuple[float, float]:
    durations = []

    for _ in range(3):
        start = perf_counter()
        count = operation()
        durations.append(perf_counter() - start)

        assert count == expected_count

    tracemalloc.start()

    try:
        count = operation()
        _, peak = tracemalloc.get_traced_memory()
    finally:
        tracemalloc.stop()

    assert count == expected_count

    return median(durations), peak / (1024**2)


def main() -> None:
    batch_size = 1000

    with TemporaryDirectory() as directory:
        file_path = Path(directory) / "claims.jsonl"

        for size in [1_000, 10_000, 100_000]:
            generate_claims_file(file_path, size)

            operations = {
                "Eager": lambda: consume(read_claims_eager(file_path)),
                "Lazy": lambda: consume(read_claims_lazy(file_path)),
                "Batch": lambda: consume(
                    chain.from_iterable(read_claims_in_batches(file_path, batch_size))
                ),
            }

            print(f"\nRecords: {size:,}")

            for name, operation in operations.items():
                duration, peak = measure(operation, size)

                print(f"{name:6} | Time: {duration:.6f}s | Peak memory: {peak:.3f} MiB")


if __name__ == "__main__":
    main()
