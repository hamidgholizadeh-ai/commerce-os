from app.agents.base_agent import BaseAgent
from app.agents.product_hunter.trend_scanner import TrendScanner
from app.agents.product_hunter.analyzer import ProductAnalyzer
from app.agents.market_intelligence.country_finder import CountryFinder


class ProductHunter(BaseAgent):

    def __init__(self):
        super().__init__("Product Hunter")
        self.scanner = TrendScanner()
        self.analyzer = ProductAnalyzer()
        self.country_finder = CountryFinder()

    def run(self):
        print("🔍 Product Hunter Started\n")

        products = self.scanner.scan()
        analyzed = self.analyzer.analyze(products)

        print("=== Global Product Opportunities ===")

        for item in analyzed:
            market = self.country_finder.find_markets(item)

            print(f"\n📦 {item['product']}")
            print(f"🌍 Category: {item['category']}")
            print(f"🔥 Trend Score: {item['trend_score']}/100")
            print(f"🌐 Global Market Score: {item['global_market_score']}/100")
            print(f"⚔ Competition: {item['competition']}")
            print(f"🎯 Best Market: {market['best_market']}")
            print(f"📈 Market Score: {market['market_score']}/100")
            print(f"✅ Recommendation: {item['recommendation']}")
