# 05 — Context Managers

## Objective

Understand how Python context managers provide reusable and exception-safe resource lifecycle management.

## Concepts

- Context Manager Protocol (`__enter__` and `__exit__`)
- Generator-based context managers (`contextlib.contextmanager`)
- Resource acquisition and cleanup
- Exception propagation
- Transaction management
- Shared and parameterized unit tests

## Implementation

Two implementations of a database transaction manager:

- `DatabaseTransaction`: class-based context manager.
- `database_transaction`: generator-based context manager.

Both implementations commit successful transactions, attempt rollback on failure, propagate exceptions, and attempt to close the connection.

## Data Engineering Applications

- Database connection management
- Atomic data loading and watermark updates
- File and temporary resource management
- Multi-source ingestion frameworks

## Testing

```bash
uv run pytest 00-python-core/exercises/05_context_managers/ -v
```

The tests use a simulated database connection to verify transaction behavior without requiring external infrastructure.

## Limitations

This exercise simulates database transactions. Production implementations require driver-specific transaction handling and additional safeguards for rollback and cleanup failures.