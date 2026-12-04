import time
from collections.abc import Callable
from functools import wraps
from typing import ParamSpec, TypeVar

P = ParamSpec("P")
R = TypeVar("R")


def log_execution(
    func: Callable[P, R],
) -> Callable[P, R]:

    @wraps(func)
    def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
        print("Starting execution")
        result = func(*args, **kwargs)
        print("Execution completed")

        return result

    return wrapper


def measure_execution_time(
    func: Callable[P, R],
) -> Callable[P, R]:

    @wraps(func)
    def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:
        start = time.perf_counter()

        try:
            return func(*args, **kwargs)
        finally:
            execution_time = time.perf_counter() - start
            print(f"{func.__name__} executed in {execution_time:.6f} seconds")

    return wrapper


def retry(
    max_attempts: int = 3,
    delay: float = 1.0,
) -> Callable[[Callable[P, R]], Callable[P, R]]:

    if max_attempts < 1:
        raise ValueError("max_attempts must be at least 1")

    if delay < 0:
        raise ValueError("delay must be non-negative")

    def decorator(func: Callable[P, R]) -> Callable[P, R]:

        @wraps(func)
        def wrapper(*args: P.args, **kwargs: P.kwargs) -> R:

            for attempt in range(1, max_attempts + 1):
                try:
                    return func(*args, **kwargs)

                except (ConnectionError, TimeoutError):
                    if attempt == max_attempts:
                        print(f"Attempt {attempt}/{max_attempts} failed.")
                        raise

                    print(f"Attempt {attempt}/{max_attempts} failed. Retrying...")

                    time.sleep(delay)

            raise RuntimeError("Unexpected retry loop termination")

        return wrapper

    return decorator


@log_execution
def calculate_amount(
    amount: float,
    factor: float = 2,
) -> float:
    return amount * factor


@measure_execution_time
def calculate_total(number_of_claims: int) -> int:
    return sum(range(number_of_claims))


@measure_execution_time
def extract_claims():
    raise ConnectionError("Unable to connect to source")


@retry(max_attempts=3, delay=1)
def extract_claims():
    print("Extracting claims")
    raise ConnectionError("Source unavailable")


def main():
    # result = calculate_amount(100, factor=3)
    # print(result)

    result_measure = calculate_total(1_000_000)
    print(result_measure)

    extract_claims()


if __name__ == "__main__":
    main()
