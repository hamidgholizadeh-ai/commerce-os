
from app.agents.base_agent import BaseAgent

class ProductHunter(BaseAgent):
    def __init__(self):
        super().__init__("Product Hunter")

    def run(self):
        print("🔍 Searching for winning products...")
