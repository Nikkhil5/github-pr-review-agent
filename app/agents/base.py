from typing import List
from ..schemas import Change, AgentComment


class BaseAgent:
    name = "base"

    async def analyze(self, changes: List[Change]) -> List[AgentComment]:
        """Analyze changes and return AgentComment list. Override in subclasses."""
        raise NotImplementedError


def summarize_changes_for_prompt(changes: List[Change], max_chars: int = 2000) -> str:
    """Create a concise prompt fragment (truncate long files)."""
    parts = []
    chars = 0
    for c in changes:
        if c.type == 'hunk':
            continue
        s = f"{c.file}:{c.new_line if c.new_line is not None else c.old_line}:{c.type}:{c.code}\n"
        if chars + len(s) > max_chars:
            parts.append("...truncated...\n")
            break
        parts.append(s)
        chars += len(s)
    return ''.join(parts)