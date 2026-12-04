# 04 — Decorators

## Objective

Understand how Python decorators extend function behavior without modifying the original business logic.

## Concepts

- First-class functions and closures
- Decoration time vs execution time
- Argument forwarding with `*args` and `**kwargs`
- Metadata preservation with `functools.wraps`
- Parameterized decorators
- Exception handling
- Generic type hints with `ParamSpec` and `TypeVar`

## Implementations

| Decorator | Description |
|---|---|
| `log_execution` | Logs function execution while preserving its result. |
| `measure_execution_time` | Measures execution time on both success and failure. |
| `retry` | Retries transient connection and timeout failures with configurable attempts and delay. |

## Testing

Tests cover argument forwarding, return values, metadata preservation, exception propagation, retry behavior and configuration validation.

Run from the repository root:

`uv run pytest 00-python-core/exercises/04_decorators -v`

## Production considerations

Production implementations may require structured logging, exponential backoff, jitter and idempotent operations.