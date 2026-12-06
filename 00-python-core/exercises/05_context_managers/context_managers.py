from collections.abc import Iterator
from contextlib import contextmanager
from types import TracebackType


class FakeConnection:
    def execute(self, query: str) -> None:
        print(f"Executing: {query}")

    def commit(self) -> None:
        print("Committing transaction")

    def rollback(self) -> None:
        print("Rolling back transaction")

    def close(self) -> None:
        print("Closing connection")


class DatabaseTransaction:
    def __enter__(self) -> FakeConnection:
        self.connection = FakeConnection()
        return self.connection

    def __exit__(
        self,
        exc_type: type[BaseException] | None,
        exc_value: BaseException | None,
        traceback: TracebackType | None,
    ) -> bool:
        try:
            if exc_type is None:
                try:
                    self.connection.commit()
                except BaseException:
                    self.connection.rollback()
                    raise
            else:
                self.connection.rollback()
        finally:
            self.connection.close()

        return False


@contextmanager
def database_transaction() -> Iterator[FakeConnection]:
    connection = FakeConnection()

    try:
        yield connection
        connection.commit()
    except BaseException:
        connection.rollback()
        raise
    finally:
        connection.close()
