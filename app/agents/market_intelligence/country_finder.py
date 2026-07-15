class CountryFinder:

    MARKET_PROFILES = {
        "Home Cooling": [
            {"country": "United States", "score": 95},
            {"country": "United Arab Emirates", "score": 92},
            {"country": "Australia", "score": 84},
        ],
        "Lifestyle": [
            {"country": "United States", "score": 91},
            {"country": "United Kingdom", "score": 86},
            {"country": "Germany", "score": 82},
        ],
        "Kitchen": [
            {"country": "United States", "score": 93},
            {"country": "Canada", "score": 87},
            {"country": "United Kingdom", "score": 85},
        ],
    }

    def find_markets(self, product):
        category = product["category"]

        markets = self.MARKET_PROFILES.get(
            category,
            [
                {"country": "United States", "score": 75},
                {"country": "United Kingdom", "score": 70},
                {"country": "Germany", "score": 68},
            ],
        )

        return {
            "product": product["product"],
            "best_market": markets[0]["country"],
            "market_score": markets[0]["score"],
            "best_markets": markets,
        }
