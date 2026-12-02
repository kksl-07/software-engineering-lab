from copy import deepcopy

def add_claim(amount: int, claims: list[int] | None = None) -> list[int]:

    if claims is None:
        claims = []

    updated_claims = claims.copy()
    updated_claims.append(amount)

    return updated_claims

def update_claims(
    claims: list[dict[str, int]]
) -> list[dict[str, int]]:

    updated_claims = claims.copy()
    updated_claims[0]["amount"] = 500

    return updated_claims