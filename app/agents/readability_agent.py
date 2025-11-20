from typing import List
from .base import BaseAgent, summarize_changes_for_prompt
from ..schemas import Change, AgentComment
from ..llm import call_llm

class ReadabilityAgent(BaseAgent):
    name = "readability"

    async def analyze(self, changes: List[Change]) -> List[AgentComment]:
        snippet = summarize_changes_for_prompt(changes)
        prompt = (
            "Find readability issues, unclear variable names, missing comments "
            "and formatting problems in these code changes:\n\n"
            f"{snippet}"
        )
        response = await call_llm(prompt)

        return [
            AgentComment(
                file="unknown",
                line=None,
                agent=self.name,
                category="readability",
                severity="low",
                message=response,
                suggestion=None,
            )
        ]
