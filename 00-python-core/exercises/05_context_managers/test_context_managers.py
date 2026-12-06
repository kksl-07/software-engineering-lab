from unittest.mock import Mock, call

import pytest

import context_managers
from context_managers import (
    DatabaseTransaction,
    FakeConnection,
    database_transaction,
)


@pytest.fixture(
    params=[DatabaseTransaction, database_transaction],
    ids=["class", "generator"],
)
def transaction(request):
    return request.param


@pytest.fixture
def connection(monkeypatch):
    mock_connection = Mock(spec=FakeConnection)

    monkeypatch.setattr(
        context_managers,
        "FakeConnection",
        Mock(return_value=mock_connection),
    )

    return mock_connection


def test_successful_transaction(transaction, connection):
    with transaction() as conn:
        assert conn is connection
        conn.execute("INSERT INTO claims")
        conn.execute("UPDATE watermark")

    assert connection.mock_calls == [
        call.execute("INSERT INTO claims"),
        call.execute("UPDATE watermark"),
        call.commit(),
        call.close(),
    ]


@pytest.mark.parametrize(
    "error_type",
    [ValueError, KeyboardInterrupt],
)
def test_failed_transaction(transaction, connection, error_type):
    error = error_type("Invalid watermark")

    with pytest.raises(error_type) as caught:
        with transaction() as conn:
            conn.execute("INSERT INTO claims")
            raise error

    assert caught.value is error

    assert connection.mock_calls == [
        call.execute("INSERT INTO claims"),
        call.rollback(),
        call.close(),
    ]


def test_commit_failure(transaction, connection):
    connection.commit.side_effect = RuntimeError("Commit failed")

    with pytest.raises(RuntimeError, match="Commit failed"):
        with transaction():
            pass

    assert connection.mock_calls == [
        call.commit(),
        call.rollback(),
        call.close(),
    ]


def test_rollback_failure_still_closes_connection(
    transaction,
    connection,
):
    connection.rollback.side_effect = RuntimeError("Rollback failed")

    with pytest.raises(RuntimeError, match="Rollback failed"):
        with transaction():
            raise ValueError("Invalid watermark")

    assert connection.mock_calls == [
        call.rollback(),
        call.close(),
    ]