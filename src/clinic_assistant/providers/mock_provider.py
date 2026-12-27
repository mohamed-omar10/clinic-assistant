import re
from clinic_assistant.prompts.templates import REFUSAL

STOP = {"what","are","the","is","on","in","of","to","a","an","do","does","how","when","where","can","i"}

class MockProvider:
    name = "mock"
    def answer(self, question, chunks):
        words = [w for w in re.findall(r"[a-z0-9]+", question.lower()) if w not in STOP and len(w) > 2]
        best, best_score = None, 0
        for chunk in chunks:
            text = chunk["text"].lower()
            score = sum(text.count(w) for w in words)
            if score > best_score:
                best, best_score = chunk, score
        if best is None or best_score == 0:
            return REFUSAL
        sentences = re.split(r"(?<=[.!?])\s+", best["text"].replace("\n", " "))
        picked = [s.strip() for s in sentences if any(w in s.lower() for w in words)]
        return " ".join(picked[:2]) if picked else best["text"].strip()[:300]
