class Orchestrator:
    def __init__(self):
        self.agents = []

    def register(self, agent):
        self.agents.append(agent)

    def run(self):
        print("🚀 Commerce OS Started")

        for agent in self.agents:
            print(f"Running {agent.name}")
            agent.run()

