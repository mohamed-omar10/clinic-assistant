import re
from clinic_assistant.prompts.templates import REFUSAL

class AskService:
    def __init__(self, store, provider):
        self.store = store
        self.provider = provider
    def ask(self, question):
        words = [w for w in re.findall(r"[a-z0-9]+", question.lower()) if len(w) > 2]
        scored = []
        for chunk in self.store.chunks:
            score = sum(chunk["text"].lower().count(w) for w in words)
            if score:
                scored.append((score, chunk))
        scored.sort(key=lambda item: item[0], reverse=True)
        top = [chunk for _, chunk in scored[:3]]
        if not top:
            return {"answer": REFUSAL, "citations": []}
        answer = self.provider.answer(question, top)
        citations = [] if answer == REFUSAL else [
            {"document_name": c["document_name"], "page": c["page"], "section": c["section"], "chunk_index": c["chunk_index"]}
            for c in top[:1]
        ]
        return {"answer": answer, "citations": citations}
