import streamlit as st
import sys, os
sys.path.append(os.path.abspath("."))

from app.diff_parser import parse_diff
from app.review_orchestrator import review_diff_orchestrator


import asyncio

st.title("Github PR Automated Review (Demo UI)")

diff = st.text_area("Paste your PR diff here", height=200)

if st.button("Review!"):
    changes = parse_diff(diff)
    loop = asyncio.new_event_loop()
    asyncio.set_event_loop(loop)
    comments = loop.run_until_complete(review_diff_orchestrator(changes))
    for c in comments:
        st.markdown(f"**{c.agent.upper()}**: {c.message}")
        if c.suggestion:
            st.info(c.suggestion)
