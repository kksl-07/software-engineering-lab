# Python Core

Practical exercises focused on writing reliable, maintainable and memory-efficient Python code for data engineering applications.

## Exercises

| Exercise | Topics | Status |
|---|---|---|
| [01 — Mutability and Side Effects](exercises/01_mutability_and_side_effects) | References, copying, side effects | Implemented |
| [02 — Feature Builder](exercises/02_feature_builder) | State ownership, defensive copying, refactoring | Implemented |
| [03 — Iterators and Generators](exercises/03_iterators_and_generators) | Lazy evaluation, generators, batch processing | Implemented |
| 04 — Decorators | Reusable behavior | Planned |
| 05 — Context Managers | Resource management | Planned |

## Development Workflow

Requirements → Implementation → Testing → Code Review → Refactoring

## Running Tests

`uv run pytest 00-python-core -v`

## Linting

`uv run ruff check 00-python-core`