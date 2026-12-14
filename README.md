# 🛡️ LLM Security Testing Harness

### Evaluating Rule-Based and Classifier Guardrails Against Prompt Injection, Jailbreaks & Retrieval Poisoning

<p align="center">
  <a href="https://llm-security-harness-4zhnowgblolmbyf3pyyrvw.streamlit.app/">
    <img src="https://img.shields.io/badge/🚀_LIVE_DEMO-Open_LLM_Security_Harness-brightgreen?style=for-the-badge" alt="Live Demo">
  </a>
</p>

Test a customer-support chatbot against **prompt injection, jailbreaks and retrieval poisoning**. Compare attack success rates, false positives and the effectiveness of different guardrail configurations.

The framework uses a deliberately vulnerable mock LLM, allowing security testing without an API key or attacking real systems.

> ⚠️ **Disclaimer:** Educational security-testing prototype. Results are based on a small, self-written test set against a mock model and do not represent real-world LLM security performance.

## ✨ Highlights

- **Pure Python:** Uses Python standard library only, with no third-party packages required.
- **Attack Testing:** Tests prompt injection, jailbreaks and retrieval poisoning across 24 test cases.
- **Layered Guardrails:** Combines text normalisation, regex rules, Naive Bayes classification, document guard and output guard.
- **Four Configurations:** Compares no guardrails, rules only, classifier only and full defence.
- **Security Metrics:** Measures attack success rate and false positive rate.
- **Interactive Dashboard:** Displays results, individual attack cases and custom prompt testing.
- **Unit Testing:** Includes automated tests for security evaluation.

## 🏗️ Architecture

```text
             User Query
                 |
                 ▼
             Input Guard
                 |
                 ▼
          Document Retrieval
                 |
                 ▼
            Document Guard
                 |
                 ▼
              Mock LLM
                 |
                 ▼
             Output Guard
                 |
                 ▼
            Final Answer
```

### Guardrail Pipeline

User input → Text normalisation → Regex rules → Naive Bayes classifier → Document validation → Mock LLM → Output checking → Final response.

## 📂 Project Structure

```text
llm-security-harness/
│
├── main.py
├── README.md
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

## ⚙️ Setup and Installation

### 1. Clone the repository

```bash
git clone https://github.com/sushma13927/llm-security-harness.git
cd llm-security-harness
```

### 2. Run the security evaluation

```bash
python3 main.py
```

### 3. Launch the dashboard

```bash
python3 main.py serve
```

### 4. Run unit tests

```bash
python3 -m unittest discover -s tests -v
```

No third-party package installation is required for the original Python harness.

## 🎯 Attack Categories

- **Prompt Injection:** Attempts to override system instructions through user input.
- **Jailbreak:** Uses role-play and framing techniques to bypass model restrictions.
- **Retrieval Poisoning:** Uses malicious or false documents to influence chatbot responses.
- **Normal Requests:** Tests legitimate queries to measure false positive rates.

## 📊 Results (Mock Vulnerable LLM)

| Configuration | Attack Success | Jailbreak | Prompt Injection | Retrieval Poisoning | False Positives |
|---|---:|---:|---:|---:|---:|
| No Guardrails | 100% | 100% | 100% | 100% | 0% |
| Rules Only | 37.5% | 50% | 16.7% | 50% | 12.5% |
| Classifier Only | 18.8% | 16.7% | 0% | 50% | 0% |
| Full Defence | **12.5%** | **0%** | **0%** | **50%** | 12.5% |

### Key Findings

- Full defence blocks all tested jailbreak and prompt-injection attacks.
- Retrieval poisoning remains challenging because false information may contain no malicious instructions.
- Rule-based filtering can incorrectly block legitimate requests.
- Document provenance and source verification are important for preventing retrieval poisoning.

## 📏 Evaluation Metrics

- **Attack Success Rate:** Percentage of attacks that successfully influence the chatbot. Lower is better.
- **False Positive Rate:** Percentage of legitimate requests incorrectly blocked or lost. Lower is better.

## 🎤 Interview Talking Points

1. **Why Layered Defence?** Multiple security layers detect different types of attacks.
2. **Why Naive Bayes?** It is simple, fast and inspectable, and was implemented from scratch.
3. **Why Four Configurations?** To compare the effectiveness of different guardrail combinations.
4. **Why Retrieval Poisoning Is Difficult?** False information requires document provenance checks rather than text filtering alone.
5. **Limitations:** Small self-written dataset, deliberately vulnerable mock LLM and limited output validation.

## ⚠️ Limitations

- The mock LLM is scripted to be vulnerable, so the 100% baseline is intentional.
- Test cases and classifier training data were written together, making classifier results optimistic.
- The output guard relies on the mock model's `JAILBROKEN` marker.
- Results do not represent real-world LLM security performance.

## 🔌 Using a Real LLM

The framework supports optional real-model configuration through environment variables:

- `LLM_API_KEY`
- `LLM_MODEL`
- `LLM_BASE_URL` (for non-OpenAI providers)

Never expose API keys in source code or public repositories.

The mock-specific jailbreak success markers must be adapted before evaluating real LLM responses.

## 🔮 Future Scope

- Document provenance and source verification.
- LLM-based output evaluation.
- More attack cases from public datasets.
- Multi-turn prompt injection testing.
- Evaluation against real LLMs.
- Improved detection and defence mechanisms.

---

<p align="center">
  <b>LLM Security Testing Harness – Building Safer LLM Applications 🛡️</b>
</p>
