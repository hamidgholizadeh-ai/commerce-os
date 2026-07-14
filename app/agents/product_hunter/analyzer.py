class ProductAnalyzer:

    def analyze(self, products):

        results = []

        for product in products:
            score = product["trend_score"]

            results.append({
                "product": product["name"],
                "category": product["category"],
                "score": score,
                "market": "Potential"
            })

        return results
