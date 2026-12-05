"""Optional LLM layer. Works without an API key (falls back to templates)."""
import os


def llm_available() -> bool:
    return bool(os.getenv("ANTHROPIC_API_KEY"))


def ask_llm(system: str, prompt: str, max_tokens: int = 500):
    if not llm_available():
        return None
    try:
        import anthropic
        client = anthropic.Anthropic()
        resp = client.messages.create(
            model=os.getenv("CLAUDE_MODEL", "claude-sonnet-5-5"),
            max_tokens=max_tokens,
            system=system,
            messages=[{"role": "user", "content": prompt}],
        )
        return "".join(b.text for b in resp.content if b.type == "text")
    except Exception as e:
        print("LLM error:", e)
        return None