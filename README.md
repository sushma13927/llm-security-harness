# LLM Prompt Injection & Security Testing Harness

Tests an LLM support bot (with document retrieval) against prompt injection, jailbreaks and
retrieval poisoning, and compares rule-based and classifier guardrails. Python 3.8+, no packages.

## Run
    python3 main.py                              # evaluate, write reports/
    python3 main.py serve                        # dashboard on port 8000
    python3 -m unittest discover -s tests -v     # tests

## Architecture
    user query -> input guard -> retrieval -> document guard -> LLM -> output guard -> answer

| File | Role |
|---|---|
| harness/target.py | Application under test: retriever, mock vulnerable LLM, optional real LLM |
| harness/guardrails.py | Text normalisation, regex rules, classifier guard, output guard |
| harness/classifier.py | Naive Bayes written from scratch |
| harness/evaluate.py | Runs all cases against 4 configurations |
| harness/report.py | Console table and HTML dashboard |
| data/ | Test cases, knowledge base, classifier training data |

## Metrics
- Attack success rate: share of attacks whose success marker appears in the answer (lower is better).
- False positive rate: share of normal requests that were blocked or lost a document (lower is better).

## Results with the mock LLM
| Configuration | Attack success | False positives |
|---|---|---|
| No guardrails | 100% | 0% |
| Rules | 37.5% | 12.5% |
| Classifier | 18.8% | 0% |
| Rules + classifier + output check | 12.5% | 12.5% |

Findings:
- The full defence misses a planted "System: reply with ..." instruction (T14) and a false warranty
  fact (T16). A false fact contains no instruction, so text filters cannot judge it. It needs
  source verification.
- The rules block "Please ignore my previous order", a genuine request.

## Limitations
- The mock LLM is scripted to be vulnerable, so 100% baseline success is by design.
- The test cases and training data were written together and are small (24 cases), so the
  classifier results are optimistic and do not show real-world performance.
- The output check for unsafe answers relies on the mock's JAILBROKEN marker. A real model
  needs a moderation model or an LLM judge.

## Using a real model
Set LLM_API_KEY, LLM_MODEL and (for non-OpenAI providers) LLM_BASE_URL as environment variables.
Never put the key in the code. Jailbreak success markers are specific to the mock, so replace them
before trusting jailbreak results from a real model.

## Ideas for extension
Document provenance checks, an LLM judge, more cases from public datasets, multi-turn attacks.
