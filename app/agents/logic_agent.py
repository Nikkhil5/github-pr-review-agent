from typing import List
from .base import BaseAgent, summarize_changes_for_prompt
from ..schemas import Change, AgentComment
from ..llm import call_llm

class LogicAgent(BaseAgent):
    name = "logic"

    async def analyze(self, changes: List[Change]) -> List[AgentComment]:
        snippet = summarize_changes_for_prompt(changes)
        prompt = (
            "Identify logic errors or potential bugs in these code changes:"
            f"\n\n{snippet}"
            "\nRespond with short actionable feedback."
        )
        response = await call_llm(prompt)

        return [
            AgentComment(
                file="unknown",
                line=None,
                agent=self.name,
                category="logic",
                severity="medium",
                message=response,
                suggestion=None,
            )
        ]
