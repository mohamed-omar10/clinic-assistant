from clinic_assistant.core.config import settings
from clinic_assistant.prompts.templates import SYSTEM_PROMPT

class OpenAIProvider:
    name = "openai"
    def answer(self, question, chunks):
        from openai import OpenAI
        client = OpenAI(api_key=settings.openai_api_key, timeout=settings.provider_timeout_seconds)
        context = "\n\n".join(c["text"] for c in chunks)
        resp = client.chat.completions.create(
            model=settings.openai_model,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": f"Documents:\n{context}\n\nQuestion: {question}"},
            ],
        )
        return resp.choices[0].message.content or ""
