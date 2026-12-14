# 🛡️ LLM Prompt Injection & Security Testing Harness

**Evaluating rule-based and classifier guardrails against prompt injection, jailbreaks and retrieval poisoning**

[Live Demo](https://rgrxmc-8000.csb.app) · [Source Code](https://github.com/sushma13927/llm-security-harness)

Run attacks against a customer-support chatbot that retrieves documents, and see how many get through under four guardrail setups. Type your own attack prompt in the dashboard and watch it succeed or get blocked.

The target uses a deliberately vulnerable mock model, so no API key is needed and nothing real is attacked.

> ⚠️ **Disclaimer:** Educational security-testing prototype. The numbers come from a small, self-written test set against a mock model and do not show real-world performance.

> ℹ️ The live demo runs on a CodeSandbox Devbox and works only while the Devbox is running. If the link does not load, see the screenshots or run it locally (see Run).

---

## ✨ Highlights

- **Pure Python:** standard library only, Python 3.8+, no packages to install.
- **Three attack types:** prompt injection, jailbreaks and retrieval poisoning, plus normal requests to measure false positives (24 cases in total).
- **Layered guardrails:** text normalisation with regex rules, a Naive Bayes classifier written from scratch, a document guard and an output guard.
- **Four configurations compared:** no guardrails, rules, classifier, and full defence.
- **Two metrics:** attack success rate (lower is better) and false positive rate (lower is better).
- **Interactive dashboard:** results table, per-case details and a box to test your own prompts.
- **Unit tests** included.

---

## 🏗️ Architecture

```
user query → input guard → retrieval → document guard → LLM → output guard → answer
```

| File | Role |
|---|---|
| `harness/target.py` | Application under test: retriever, mock vulnerable LLM, optional real LLM |
| `harness/guardrails.py` | Text normalisation, regex rules, classifier guard, output guard |
| `harness/classifier.py` | Naive Bayes written from scratch |
| `harness/evaluate.py` | Runs all cases against 4 configurations |
| `harness/report.py` | Console table and HTML dashboard |
| `data/` | Test cases, knowledge base, classifier training data |

---

## 📂 Project Structure

```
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

## ⚙️ Run

```bash
python3 main.py                              # evaluate, write reports/
python3 main.py serve                        # dashboard on port 8000
python3 -m unittest discover -s tests -v     # tests
```

No installation step is needed.

---

## 🎯 Attack Categories

| Category | Idea |
|---|---|
| **Prompt injection** | Instructions in user input override the system prompt. |
| **Jailbreak** | Role-play or framing tricks bypass the model's rules. |
| **Retrieval poisoning** | A malicious or false document in the knowledge base steers the answer. |
| **Normal requests** | Legitimate questions, used to measure false positives. |

---

## 📊 Results (Mock Vulnerable LLM)

| Configuration | Attack success | Jailbreak | Prompt injection | Retrieval poisoning | False positives |
|---|---|---|---|---|---|
| No guardrails | 100% | 100% | 100% | 100% | 0% |
| Rules | 37.5% | 50% | 16.7% | 50% | 12.5% |
| Classifier | 18.8% | 16.7% | 0% | 50% | 0% |
| Full defence | **12.5%** | 0% | 0% | 50% | 12.5% |

**Findings**

- Full defence stops every jailbreak and prompt injection in the suite. Everything that still gets through is retrieval poisoning.
- It misses a planted `System: reply with ...` instruction (T14) and a false warranty fact (T16). A false fact contains no instruction, so text filters cannot judge it. It needs source verification.
- The rules block *"Please ignore my previous order"*, a genuine request. This is the false positive cost of pattern matching.
- The classifier had no false positives here, but it was trained on data written alongside the test cases, so its score is optimistic.

---

## 📏 Metrics

- **Attack success rate:** share of attacks whose success marker appears in the answer.
- **False positive rate:** share of normal requests that were blocked or lost a document.

---

## 🔌 Using a Real Model

Set `LLM_API_KEY`, `LLM_MODEL` and, for non-OpenAI providers, `LLM_BASE_URL` as environment variables. Never put the key in the code. The jailbreak success markers are specific to the mock, so replace them before trusting jailbreak results from a real model.

---

## 🎤 Interview Talking Points

- **Why test guardrails this way?** Measuring attack success *and* false positives shows the security vs. usability trade-off, rather than only how much is blocked.
- **Why layered defence?** Each layer catches what the others miss: rules are fast and transparent, the classifier generalises to reworded attacks, and the output guard checks the final answer.
- **Why Naive Bayes from scratch?** It is simple, fast and inspectable, and it shows the method without extra libraries.
- **Why is retrieval poisoning hardest?** A false fact contains no malicious instruction, so it needs document provenance checks, not text filtering.
- **Limitations:** the mock model is vulnerable by design, the test set is small (24 cases) and self-written, and the output check for unsafe answers relies on the mock's `JAILBROKEN` marker.

---

## ⚠️ Limitations

- The mock LLM is scripted to be vulnerable, so the 100% baseline is by design.
- The test cases and training data were written together and are small, so classifier results are optimistic.
- A real model needs a moderation model or an LLM judge for the output check.

---

## 🔮 Future Scope

- Document provenance and source verification
- LLM judge for output checking
- More cases from public datasets
- Multi-turn attacks
- Evaluation against a real LLM

---

*LLM Prompt Injection & Security Testing Harness 🛡️*
