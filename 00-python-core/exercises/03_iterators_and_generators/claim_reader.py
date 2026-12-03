import json
from collections.abc import Iterator
from pathlib import Path


def read_claims_eager(file_path: Path) -> list[dict]:
    claims = []
    with open(file_path, "r", encoding="utf-8") as file:
        for line in file:
            claims.append(json.loads(line))

    return claims


def read_claims_lazy(file_path: Path) -> Iterator[dict]:

    with open(file_path, "r", encoding="utf-8") as file:
        for line in file:
            yield json.loads(line)


def read_claims_in_batches(
    file_path: Path,
    batch_size: int,
) -> Iterator[list[dict]]:

    if batch_size <= 0:
        raise ValueError("batch_size must be greater than zero")

    batch = []
    for claim in read_claims_lazy(file_path):
        batch.append(claim)
        if len(batch) == batch_size:
            yield batch
            batch = []

    # Handle the remaining records
    if batch:
        yield batch


def main() -> None:
    file_path = Path(__file__).with_name("claims.jsonl")
    claims_eager = read_claims_eager(file_path)
    print("Eager implementation")
    print(claims_eager)
    claims_lazy = read_claims_lazy(file_path)
    print("Lazy implementation")
    for claim in claims_lazy:
        print(claim)

    for index, batch in enumerate(
        read_claims_in_batches(file_path, batch_size=3),
        start=1,
    ):
        print(f"Batch {index}")
        print(batch)


if __name__ == "__main__":
    main()
