import glob
import os
import subprocess
import sys

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="LLM Security Harness", page_icon="🛡️", layout="wide")

ROOT = os.path.dirname(os.path.abspath(__file__))

st.title("🛡️ LLM Prompt Injection & Security Testing Harness")
st.caption(
    "Tests an LLM support bot against prompt injection, jailbreaks and retrieval poisoning, "
    "and compares rule-based and classifier guardrails. Educational prototype using a mock vulnerable model."
)


@st.cache_data(show_spinner="Running the evaluation (24 cases x 4 configurations)...")
def run_evaluation():
    proc = subprocess.run(
        [sys.executable, "main.py"],
        cwd=ROOT,
        capture_output=True,
        text=True,
        timeout=300,
    )
    return proc.stdout, proc.stderr, proc.returncode


stdout, stderr, code = run_evaluation()

if code != 0:
    st.error("The evaluation failed. Details below.")
    st.code(stderr or stdout)
else:
    st.subheader("Results")
    reports = sorted(glob.glob(os.path.join(ROOT, "reports", "*.html")))
    if reports:
        with open(reports[0], "r", encoding="utf-8") as f:
            components.html(f.read(), height=1100, scrolling=True)
        st.caption(
            "This is the generated report. The live prompt-testing box is only available "
            "when you run the project locally with `python3 main.py serve`."
        )
    else:
        st.info("No HTML report was found, so the console output is shown instead.")

    with st.expander("Console output"):
        st.code(stdout)

st.markdown(
    "[Source code on GitHub](https://github.com/sushma13927/llm-security-harness)"
)
