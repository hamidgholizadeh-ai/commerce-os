class ProductAnalyzer:

    def analyze(self, products):

        results = []

        for product in products:

            trend_score = product["trend_score"]

            # Global market scoring
            global_score = min(
                100,
                trend_score + 5
            )

            competition = "Medium"

            if global_score >= 90:
                recommendation = "Strong Candidate"
            elif global_score >= 75:
                recommendation = "Consider"
            else:
                recommendation = "Weak"

            results.append({
                "product": product["name"],
                "category": product["category"],
                "trend_score": trend_score,
                "global_market_score": global_score,
                "competition": competition,
                "recommendation": recommendation
            })

        return results
