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

        print("=== Product Opportunities ===")

        for item in analyzed:
            print(f"\n📦 {item['product']}")
            print(f"🏷 Category: {item['category']}")
            print(f"⭐ Score: {item['score']}/100")
            print(f"📊 Market: {item['market']}")
