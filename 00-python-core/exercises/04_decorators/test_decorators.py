from unittest.mock import Mock, call

import pytest

from decorators import (
    log_execution,
    measure_execution_time,
    retry,
)


def test_log_execution(capsys):
    operation = Mock(return_value=300)
    decorated = log_execution(operation)

    result = decorated(100, factor=3)

    assert result == 300
    operation.assert_called_once_with(100, factor=3)

    assert capsys.readouterr().out.splitlines() == [
        "Starting execution",
        "Execution completed",
    ]


def test_metadata_preservation():
    def calculate_amount(amount: float) -> float:
        """Calculate claim amount."""
        return amount * 2

    decorated = log_execution(calculate_amount)

    assert decorated.__name__ == calculate_amount.__name__
    assert decorated.__doc__ == calculate_amount.__doc__
    assert decorated.__annotations__ == calculate_amount.__annotations__
    assert decorated.__wrapped__ is calculate_amount
    assert decorated is not calculate_amount


def test_measure_execution_time_success(capsys):
    @measure_execution_time
    def calculate_amount(amount):
        return amount * 2

    assert calculate_amount(100) == 200

    output = capsys.readouterr().out
    assert "calculate_amount executed in" in output


def test_measure_execution_time_failure(capsys):
    error = ConnectionError("Source unavailable")

    @measure_execution_time
    def extract_claims():
        raise error

    with pytest.raises(ConnectionError) as exc_info:
        extract_claims()

    assert exc_info.value is error

    output = capsys.readouterr().out
    assert "extract_claims executed in" in output


def test_retry_success_on_first_attempt(monkeypatch):
    sleep = Mock()
    monkeypatch.setattr("decorators.time.sleep", sleep)

    operation = Mock(return_value=200)
    decorated = retry(max_attempts=3, delay=1)(operation)

    assert decorated(100) == 200

    operation.assert_called_once_with(100)
    sleep.assert_not_called()


@pytest.mark.parametrize(
    "exception_type",
    [ConnectionError, TimeoutError],
)
def test_retry_success_after_failures(monkeypatch, exception_type):
    sleep = Mock()
    monkeypatch.setattr("decorators.time.sleep", sleep)

    operation = Mock(
        side_effect=[
            exception_type("Temporary failure"),
            exception_type("Temporary failure"),
            200,
        ]
    )

    decorated = retry(max_attempts=3, delay=1)(operation)

    assert decorated(100) == 200
    assert operation.call_args_list == [call(100)] * 3
    assert sleep.call_args_list == [call(1), call(1)]


def test_retry_exhausted(monkeypatch):
    sleep = Mock()
    monkeypatch.setattr("decorators.time.sleep", sleep)

    error = ConnectionError("Source unavailable")
    operation = Mock(side_effect=error)

    decorated = retry(max_attempts=3, delay=1)(operation)

    with pytest.raises(ConnectionError) as exc_info:
        decorated()

    assert exc_info.value is error
    assert operation.call_count == 3
    assert sleep.call_count == 2


def test_retry_non_retryable_exception(monkeypatch):
    sleep = Mock()
    monkeypatch.setattr("decorators.time.sleep", sleep)

    operation = Mock(side_effect=ValueError("Invalid data"))

    decorated = retry(max_attempts=3, delay=1)(operation)

    with pytest.raises(ValueError, match="Invalid data"):
        decorated()

    operation.assert_called_once()
    sleep.assert_not_called()


@pytest.mark.parametrize(
    "max_attempts, delay",
    [
        (0, 1),
        (-1, 1),
        (3, -1),
    ],
)
def test_retry_invalid_configuration(max_attempts, delay):
    with pytest.raises(ValueError):
        retry(max_attempts=max_attempts, delay=delay)