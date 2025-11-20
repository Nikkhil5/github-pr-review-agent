"""
FastAPI app for reviewing diffs.
Run with: uvicorn app.main:app --reload
"""

import os
from dotenv import load_dotenv

# Load .env at startup for both local and production runs
load_dotenv()

from fastapi import FastAPI, HTTPException
from app.schemas import ReviewRequest, ReviewResponse  # Absolute import
from app.diff_parser import parse_diff  # Absolute import
from app.review_orchestrator import review_diff_orchestrator  # Absolute import
import logging

app = FastAPI(title="PR Review Agent")
logger = logging.getLogger("uvicorn.error")

@app.post("/review-diff/", response_model=ReviewResponse)
async def review_diff_api(req: ReviewRequest):
    print("FASTAPI API KEY:", os.getenv("PERPLEXITY_API_KEY"))  # DEBUG

    if not req.diff or len(req.diff.strip()) == 0:
        raise HTTPException(status_code=400, detail="Empty diff")
    try:
        # Ensure we pass parsed changes, not a string!
        changes = parse_diff(req.diff)
        comments = await review_diff_orchestrator(changes)
        print("REVIEW DONE, COMMENT COUNT:", len(comments))
        return ReviewResponse(comments=comments)
    except Exception as e:
        logger.exception("Failed to review diff")
        print("ERROR:", repr(e))
        raise HTTPException(status_code=500, detail=str(e))
