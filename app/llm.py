"""
Async Perplexity LLM adapter with mock fallback for local/dev.
Exports: get_llm, call_llm
"""

import os
import asyncio

import httpx

class MockLLM:
    async def generate(self, prompt: str, *, timeout: int = 10) -> str:
        # Fast deterministic mock for offline/dev
        await asyncio.sleep(0.05)
        reduce = prompt.strip().replace('\n', ' ')[:300]
        return f"[MOCK RESPONSE] {reduce!s}"

class RealLLM:
    """
    Async Perplexity LLM adapter.
    Uses PERPLEXITY_API_KEY from environment.
    """
    def __init__(self):
        self.api_key = os.getenv("PERPLEXITY_API_KEY")
        if not self.api_key:
            raise RuntimeError("PERPLEXITY_API_KEY not set in the environment")

    async def generate(self, prompt: str, *, timeout: int = 20) -> str:
        url = "https://api.perplexity.ai/chat/completions"
        payload = {
            # Use only Perplexity-supported models:
            "model": "sonar",  # Update with current working model from docs!
            "messages": [
                {"role": "user", "content": prompt}
            ],
            "stream": False
        }
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json"
        }
        async with httpx.AsyncClient(timeout=timeout) as client:
            r = await client.post(url, json=payload, headers=headers)
            print("Perplexity API raw response:", r.text)  # Debug, remove in production
            r.raise_for_status()
            resp = r.json()
            # Defensive: Make sure response structure is as expected
            return resp["choices"][0]["message"]["content"]

def get_llm():
    if os.getenv("PERPLEXITY_API_KEY"):
        return RealLLM()
    return MockLLM()

async def call_llm(prompt: str, *, agent_name: str = "agent", timeout: int = 15) -> str:
    llm = get_llm()
    try:
        return await asyncio.wait_for(llm.generate(prompt, timeout=timeout), timeout=timeout)
    except asyncio.TimeoutError:
        return "[LLM_TIMEOUT] The language model timed out."
    except Exception as e:
        return f"[LLM_ERROR] {str(e)}"
