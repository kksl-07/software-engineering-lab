from mutability import add_claim, update_claims


def test_add_claim_does_not_modify_input():

    existing_claims = [100, 200]

    result = add_claim(300, existing_claims)

    assert existing_claims == [100, 200]
    assert result == [100, 200, 300]
    assert result is not existing_claims

    assert add_claim(400) == [400]
    assert add_claim(500) == [500]

def test_add_claim_without_existing_claims():
    assert add_claim(400) == [400]
    assert add_claim(500) == [500]

def test_update_claim():

    original_claims = [
        {"claim_id": 1, "amount": 100},
        {"claim_id": 2, "amount": 200}
    ]

    result = update_claims(original_claims)
    assert original_claims == result