def has_shared_id_naive(
    left_user_ids: list[str],
    right_user_ids: list[str],
) -> bool:
    for left_id in left_user_ids:
        for right_id in right_user_ids:
            if left_id == right_id:
                return True
    return False

def has_shared_id_with_set(
    left_user_ids: list[str],
    right_user_ids: list[str],
) -> bool:

    left_set = set(left_user_ids)
    for right_id in right_user_ids:
        if right_id in left_set:
            return True
    return False


def main():
    left_user_ids = []
    right_user_ids = ["u2"]
    return has_shared_id_with_set(
        left_user_ids,
        right_user_ids
    )

if __name__ == "__main__":
    print(main())