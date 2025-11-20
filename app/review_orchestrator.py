from typing import List
from app.schemas import Change, AgentComment
from app.agents.logic_agent import LogicAgent
from app.agents.readability_agent import ReadabilityAgent
from app.agents.performance_agent import PerformanceAgent
from app.agents.security_agent import SecurityAgent

logic_agent = LogicAgent()
readability_agent = ReadabilityAgent()
performance_agent = PerformanceAgent()
security_agent = SecurityAgent()

async def review_diff_orchestrator(changes: List[Change]) -> List[AgentComment]:
    results: List[AgentComment] = []

    # Run all agents
    logic_results = await logic_agent.analyze(changes)
    readability_results = await readability_agent.analyze(changes)
    performance_results = await performance_agent.analyze(changes)
    security_results = await security_agent.analyze(changes)

    # Combine results
    results.extend(logic_results)
    results.extend(readability_results)
    results.extend(performance_results)
    results.extend(security_results)

    return results
