from feature_builder import FeatureBuilder


def test_build_calculates_risk_score():

    builder_a = FeatureBuilder()
    builder_b = FeatureBuilder()

    a = builder_a.build(
        {
            "driver_age": 30,
            "claims": 2,
        }
    )

    b = builder_b.build(
        {
            "driver_age": 50,
        }
    )

    print(a is b)


def test_build_isolates_state_between_instances():

    builder_a = FeatureBuilder()
    builder_b = FeatureBuilder()

    builder_a.build({"claims": 2})

    result = builder_b.build({"driver_age": 50})

    assert "claims" not in result
    assert result["risk_score"] == 0.0


def test_build_isolates_state_between_calls():
    builder = FeatureBuilder(defaults={})

    first = builder.build(
        {
            "driver_age": 30,
            "claims": 2,
        }
    )

    second = builder.build(
        {
            "driver_age": 50,
        }
    )

    assert first["driver_age"] == 30
    assert first["risk_score"] == 0.8

    assert second["driver_age"] == 50
    assert second["risk_score"] == 0.0

    assert first is not second
