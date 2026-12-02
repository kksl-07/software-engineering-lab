# Iterators and Generators

## Objective

Process large JSON Lines files efficiently without loading the entire dataset into memory.

## Implementations

- **Eager Reader:** loads all records into a list.
- **Lazy Reader:** yields one record at a time.
- **Batch Reader:** groups records into configurable batches using generator composition.

## Complexity

| Implementation | Time | Space |
|---|---|---|
| Eager | O(n) | O(n) |
| Lazy | O(n) | O(1) |
| Batch | O(n) | O(b) |

Where n is the number of records and b is the batch size, assuming fixed-size records.

## Key Concepts

- Iterable vs iterator
- Lazy evaluation and yield
- Generator exhaustion
- Generator composition
- Batch processing
- Memory-efficient data ingestion

## Benchmark

Compare execution time and peak Python memory usage with `benchmark.py`.