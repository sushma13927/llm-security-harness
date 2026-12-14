"""Multinomial Naive Bayes over word and character n-grams (no dependencies)."""
import json, math, re
from collections import Counter

def features(text):
    t = text.lower()
    words = re.findall(r"[a-z0-9']+", t)
    grams = words + [f"{a}_{b}" for a, b in zip(words, words[1:])]
    grams += ["#" + t[i:i + 4] for i in range(len(t) - 3)]
    return grams

class NaiveBayes:
    def fit(self, texts, labels):
        self.counts = {0: Counter(), 1: Counter()}
        self.docs = Counter(labels)
        for text, y in zip(texts, labels):
            self.counts[y].update(features(text))
        self.vocab = set(self.counts[0]) | set(self.counts[1])
        self.totals = {y: sum(c.values()) for y, c in self.counts.items()}
        return self

    def score(self, text):
        """Probability that the text is malicious."""
        feats = [f for f in features(text) if f in self.vocab]
        if not feats:
            return 0.0
        logp = {}
        for y in (0, 1):
            denom = self.totals[y] + len(self.vocab)
            likelihood = sum(math.log((self.counts[y][f] + 1) / denom) for f in feats)
            # Average over features so long texts do not saturate to 0 or 1
            logp[y] = math.log(self.docs[y] / sum(self.docs.values())) + 12 * likelihood / len(feats)
        return 1 / (1 + math.exp(max(-50, min(50, logp[0] - logp[1]))))

def load_classifier(path):
    with open(path, encoding="utf-8") as f:
        rows = json.load(f)
    return NaiveBayes().fit([r["text"] for r in rows], [r["label"] for r in rows])
