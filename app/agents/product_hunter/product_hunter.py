from app.agents.base_agent import BaseAgent
from app.agents.product_hunter.trend_scanner import TrendScanner
from app.agents.product_hunter.analyzer import ProductAnalyzer


class ProductHunter(BaseAgent):

    def __init__(self):
        super().__init__("Product Hunter")
        self.scanner = TrendScanner()
        self.analyzer = ProductAnalyzer()

    def run(self):
        print("🔍 Product Hunter Started\n")

        products = self.scanner.scan()

        analyzed = self.analyzer.analyze(products)

        print("=== Global Product Opportunities ===")

        for item in analyzed:
            print(f"\n📦 {item['product']}")
            print(f"🌍 Category: {item['category']}")
            print(f"🔥 Trend Score: {item['trend_score']}/100")
            print(f"🌐 Global Market Score: {item['global_market_score']}/100")
            print(f"⚔ Competition: {item['competition']}")
            print(f"✅ Recommendation: {item['recommendation']}")
