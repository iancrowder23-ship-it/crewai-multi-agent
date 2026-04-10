llm=LLM(
    model="anthropic/claude-sonnet-4-5-20250929",  # ← Model specified here
    api_key=os.getenv("ANTHROPIC_API_KEY")  # ← API key from .env
)