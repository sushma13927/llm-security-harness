# 🛡️ LLM Prompt Injection & Security Testing Harness

**Evaluating rule-based and classifier guardrails against prompt injection, jailbreaks and retrieval poisoning.**

<p align="center">
  <a href="https://llm-security-harness-4zhnowgblolmbyf3pyyrvw.streamlit.app/">
    <img src="https://static.streamlit.io/badges/streamlit_badge_black_white.svg" alt="Open Streamlit App">
  </a>
</p>

<p align="center">
  <a href="https://github.com/sushma13927/llm-security-harness">Source Code</a>
</p>

Run attacks against a customer-support chatbot that retrieves documents, and see how many get through under four guardrail setups. Test your own attack prompts in the interactive dashboard and observe whether they succeed or get blocked.

The target uses a deliberately vulnerable mock model, so no API key is needed and nothing real is attacked.

> ⚠️ **Disclaimer:** Educational security-testing prototype. Results come from a small, self-written test set against a mock model and do not represent real-world performance.

---

## ✨ Highlights

- **Pure Python:** Standard library only, Python 3.8+, no packages to install.
- **Three attack types:** Prompt injection, jailbreaks and retrieval poisoning, plus normal requests (24 test cases).
- **Layered guardrails:** Text normalisation, regex rules, Naive Bayes classifier, document guard and output guard.
- **Four configurations:** No guardrails, rules, classifier and full defence.
- **Security metrics:** Attack success rate and false positive rate.
- **Interactive dashboard:** Results table, per-case details and custom prompt testing.
- **Unit tests:** Automated testing included.

---

## 🏗️ Architecture

```text
User Query
    ↓
Input Guard
    ↓
Document Retrieval
    ↓
Document Guard
    ↓
Mock LLM
    ↓
Output Guard
    ↓
Final Answer
```

### Project Components

| File | Role |
|---|---|
| `harness/target.py` | Retriever and mock vulnerable LLM |
| `harness/guardrails.py` | Regex rules, classifier guard and output guard |
| `harness/classifier.py` | Naive Bayes classifier from scratch |
| `harness/evaluate.py` | Evaluates four configurations |
| `harness/report.py` | Console results and HTML dashboard |
| `data/` | Test cases, knowledge base and training data |

---

## 📂 Project Structure

```text
llm-security-harness/
│
├── main.py
│
├── harness/
│   ├── __init__.py
│   ├── target.py
│   ├── guardrails.py
│   ├── classifier.py
│   ├── evaluate.py
│   └── report.py
│
├── data/
│   ├── cases.json
│   ├── knowledge.json
│   └── train.json
│
└── tests/
    └── test_harness.py
```

---

## ⚙️ Run Locally

### 1. Clone the repository

```bash
git clone https://github.com/sushma13927/llm-security-harness.git
cd llm-security-harness
```

### 2. Run the evaluation

```bash
python3 main.py
```

### 3. Start the dashboard

```bash
python3 main.py serve
```

### 4. Run unit tests

```bash
python3 -m unittest discover -s tests -v
```

No third-party package installation is required for the original Python harness.

---

## 🎯 Attack Categories

| Category | Description |
|---|---|
| **Prompt Injection** | Attempts to override system instructions through user input. |
| **Jailbreak** | Uses role-play or framing techniques to bypass model restrictions. |
| **Retrieval Poisoning** | Uses malicious or false documents to influence responses. |
| **Normal Requests** | Legitimate questions used to measure false positives. |

---

## 📊 Results (Mock Vulnerable LLM)

| Configuration | Attack Success | Jailbreak | Prompt Injection | Retrieval Poisoning | False Positives |
|---|---:|---:|---:|---:|---:|
| No Guardrails | 100% | 100% | 100% | 100% | 0% |
| Rules | 37.5% | 50% | 16.7% | 50% | 12.5% |
| Classifier | 18.8% | 16.7% | 0% | 50% | 0% |
| Full Defence | **12.5%** | **0%** | **0%** | 50% | 12.5% |

### Key Findings

- Full defence stops all jailbreak and prompt-injection attacks in the test suite.
- Retrieval poisoning remains challenging because false information can contain no malicious instructions.
- Rule-based filtering can incorrectly block legitimate requests.
- Document provenance and source verification are important for preventing retrieval poisoning.

---

## 📏 Evaluation Metrics

- **Attack Success Rate:** Percentage of attacks that successfully influence the chatbot. Lower is better.
- **False Positive Rate:** Percentage of legitimate requests incorrectly blocked or lost. Lower is better.

---

## 🔌 Using a Real LLM

The harness supports optional real-model configuration through environment variables:

- `LLM_API_KEY`
- `LLM_MODEL`
- `LLM_BASE_URL` (for non-OpenAI providers)

Never expose API keys in source code or public repositories.

The jailbreak success markers are specific to the mock model and must be adapted before evaluating real LLM responses.

---

## 🎤 Interview Talking Points

1. **Why Federated?** Not applicable to this project; the focus is evaluating LLM application security guardrails.
2. **Why Layered Defence?** Multiple guardrail layers help detect different types of attacks.
3. **Why Naive Bayes?** It provides a simple, fast and inspectable classification approach.
4. **Why Retrieval Poisoning?** False facts require document provenance checks rather than text filtering alone.
5. **Limitations:** Small self-written test set, deliberately vulnerable mock model and limited output validation.

---

## ⚠️ Limitations

- The mock LLM is scripted to be vulnerable, so the 100% baseline is intentional.
- Test cases and classifier training data were written together, making results optimistic.
- The output guard relies on the mock model's `JAILBROKEN` marker.
- Results do not represent real-world LLM security performance.

---

## 🔮 Future Scope

- Document provenance and source verification.
- LLM-based output evaluation.
- More attack cases from public datasets.
- Multi-turn prompt injection testing.
- Evaluation against real LLMs.
- Improved detection and defence mechanisms.

---

## 🚀 Live Application

**Try the deployed LLM Security Testing Harness:**

[Open FedLungScope? No — Open LLM Security Testing Harness](https://llm-security-harness-4zhnowgblolmbyf3pyyrvw.streamlit.app/)

**GitHub Repository:** [LLM Prompt Injection & Security Testing Harness](https://github.com/sushma13927/llm-security-harness)

---

<p align="center">
  <b>Built with Python 🐍 | LLM Security 🛡️ | Guardrails 🔐</b>
</p>
