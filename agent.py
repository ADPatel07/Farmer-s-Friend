from google.adk.agents import SequentialAgent, ParallelAgent
from google.adk.runners import InMemoryRunner

from sub_agents.info_extractor import info_extractor_agent
from sub_agents.soil_expert import soil_expert_agent
from sub_agents.weather_expert import weather_expert_agent
from sub_agents.agronomic_expert import agronomic_expert_agent
from sub_agents.market_expert import market_expert_agent
from sub_agents.synthesis import synthesis_agent

marketResearch = SequentialAgent(
    name="marketResearch",
    sub_agents=[agronomic_expert_agent, market_expert_agent],
)

parallel_research_team = ParallelAgent(
    name="ParallelResearchTeam",
    sub_agents=[soil_expert_agent, weather_expert_agent, marketResearch],
)


root_agent = SequentialAgent(
    name="ResearchSystem",
    sub_agents=[info_extractor_agent, parallel_research_team, synthesis_agent],
)

async def main():
    while True:
        user_input = input("You: ")
        runner = InMemoryRunner(agent=root_agent)
        print("it takes a while to respond...")
        response = await runner.run_debug(user_input, quiet=True)
        print("AI Agent:", response[-1].content.parts[0].text)

if __name__ == "__main__":
    import asyncio
    asyncio.run(main())