class FeatureBuilder:
    def __init__(self, defaults: dict[str, float] | None = None):
        if defaults is not None:
            self.defaults = defaults.copy()
        else:
            self.defaults = {}

    def build(self, quote: dict[str, float]) -> dict[str, float]:
        updated_features = self.defaults.copy()
        updated_features.update(quote)

        updated_features["risk_score"] = updated_features.get("claims", 0) * 0.4

        return updated_features
