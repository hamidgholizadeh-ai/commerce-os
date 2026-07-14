from app.orchestrator.orchestrator import Orchestrator
from app.agents.product_hunter.product_hunter import ProductHunter


def main():
    orchestrator = Orchestrator()

    orchestrator.register(ProductHunter())

    orchestrator.run()


if __name__ == "__main__":
    main()
