from analyze_operations import (
    has_shared_id_naive,
    has_shared_id_with_set)

def generate_users(number_of_users: int) -> list[dict[str, str]]:
    return [
        f"u{index}"
        for index in range(number_of_users)
    ]