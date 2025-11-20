from typing import List
from .base import BaseAgent, summarize_changes_for_prompt
from ..schemas import Change, AgentComment
from ..llm import call_llm

class PerformanceAgent(BaseAgent):
    name = "performance"

    async def analyze(self, changes: List[Change]) -> List[AgentComment]:
        snippet = summarize_changes_for_prompt(changes)
        prompt = (
            "Identify performance issues, inefficient loops, and heavy operations "
            "in these code changes:\n\n"
            f"{snippet}"
        )
        response = await call_llm(prompt)

        return [
            AgentComment(
                file="unknown",
                line=None,
                agent=self.name,
                category="performance",
                severity="medium",
                message=response,
                suggestion=None,
            )
        ]
