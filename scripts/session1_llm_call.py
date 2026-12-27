"""Session 1: first LLM call. Runs offline with the mock provider."""
import os

def main():
    key = os.getenv("OPENAI_API_KEY")
    if not key:
        print("No OPENAI_API_KEY set: mock provider answer.")
        print("The clinic is open Sunday to Thursday, 8 AM to 4 PM.")
        return
    from openai import OpenAI
    client = OpenAI(api_key=key)
    resp = client.chat.completions.create(
        model=os.getenv("OPENAI_MODEL", "gpt-4o-mini"),
        messages=[{"role": "user", "content": "Say hello from the clinic assistant."}],
        timeout=30,
    )
    print(resp.choices[0].message.content)

if __name__ == "__main__":
    main()
