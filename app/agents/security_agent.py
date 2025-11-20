from typing import List
from .base import BaseAgent, summarize_changes_for_prompt
from ..schemas import Change, AgentComment
from ..llm import call_llm

class SecurityAgent(BaseAgent):
    name = "security"

    async def analyze(self, changes: List[Change]) -> List[AgentComment]:
        snippet = summarize_changes_for_prompt(changes)
        prompt = (
            "Review these code changes for security vulnerabilities, unsafe patterns, "
            "injection risks, secrets, or misuse of sensitive APIs:\n\n"
            f"{snippet}"
        )
        response = await call_llm(prompt)

        return [
            AgentComment(
                file="unknown",
                line=None,
                agent=self.name,
                category="security",
                severity="high",
                message=response,
                suggestion=None,
            )
        ]
