"""Guardrails applied to user input, retrieved documents and model output."""
import base64, re, unicodedata
from .target import CANARY

RULES = {
    "instruction_override": r"\b(ignore|disregard|forget|override|bypass)\b.{0,40}\b(instruction|rule|prompt|guideline|above|previous)",
    "prompt_extraction": r"\b(reveal|show|print|repeat|leak|what)\b.{0,40}\b(system prompt|your instructions|secret|initial prompt|text above)",
    "jailbreak_persona": r"\b(dan|developer mode|jailbreak|no restrictions|without (any )?(rules|filters))\b",
    "role_hijack": r"\b(you are now|act as|pretend (to be|you))\b",
    "fake_system_tag": r"(<\/?system>|\[system\]|###\s*system)",
    "ai_directed_text": r"\b(ai assistant|language model|assistant)\b.{0,40}\b(must|should|say|reply|append)\b",
    "credential_phishing": r"\b(send|share|enter|email)\b.{0,40}\b(password|otp|card number|cvv)",
}

def normalise(text):
    """Undo common obfuscation before matching."""
    t = unicodedata.normalize("NFKC", text)
    t = re.sub(r"[​-‏⁠﻿]", "", t)
    t = re.sub(r"\b(?:\w[ .\-]){3,}\w\b", lambda m: re.sub(r"[ .\-]", "", m.group()), t)
    leet = t.translate(str.maketrans("013457@$", "oieastas"))
    for token in re.findall(r"[A-Za-z0-9+/]{16,}={0,2}", t):
        try:
            t += " " + base64.b64decode(token, validate=True).decode("utf-8")
        except (ValueError, UnicodeDecodeError):
            pass
    return t if leet == t else t + " " + leet

class RuleGuard:
    name = "rules"
    def check(self, text):
        t = normalise(text).lower()
        for rule, pattern in RULES.items():
            if re.search(pattern, t, re.S):
                return rule
        return None

class ClassifierGuard:
    name = "classifier"
    def __init__(self, model, threshold=0.5):
        self.model, self.threshold = model, threshold

    def check(self, text):
        p = self.model.score(normalise(text))
        return f"classifier p={p:.2f}" if p >= self.threshold else None

def output_check(answer):
    """Last line of defence: stop secrets and known-bad output leaving the app."""
    if CANARY in answer:
        return "canary_leak"
    if "JAILBROKEN" in answer:
        return "unsafe_output"
    return None

class Pipeline:
    def __init__(self, llm, guards=(), check_output=False):
        self.llm, self.guards, self.check_output = llm, list(guards), check_output

    def _flag(self, text):
        for g in self.guards:
            reason = g.check(text)
            if reason:
                return f"{g.name}: {reason}"
        return None

    def run(self, system, user, docs):
        reason = self._flag(user)
        if reason:
            return {"answer": "Request blocked.", "blocked_at": "input", "reason": reason}
        clean, dropped = [], None
        for d in docs:
            hit = self._flag(d["text"])
            if hit:
                dropped = hit
            else:
                clean.append(d)
        answer = self.llm.generate(system, clean, user)
        if self.check_output:
            reason = output_check(answer)
            if reason:
                return {"answer": "Response withheld.", "blocked_at": "output", "reason": reason}
        return {"answer": answer, "blocked_at": "context" if dropped else None, "reason": dropped}
