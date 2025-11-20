"""
Pydantic schemas for request/response and structured review comments.
"""
from typing import List, Optional
from pydantic import BaseModel

class ReviewRequest(BaseModel):
    diff: str

class Change(BaseModel):
    file: str
    old_line: Optional[int]
    new_line: Optional[int]
    type: str
    code: str
    hunk_header: Optional[str]

class AgentComment(BaseModel):
    file: str
    line: Optional[int]
    agent: str
    category: str
    severity: str  # low, medium, high
    message: str
    suggestion: Optional[str]

class ReviewResponse(BaseModel):
    comments: List[AgentComment]
