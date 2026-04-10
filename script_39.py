def load_prompt(phase: int, prompt_name: str) -> str:
    """Load a prompt file from the prompts directory."""
    prompt_path = Path(__file__).parent / "prompts" / f"phase{phase}" / f"{prompt_name}.md"
    if prompt_path.exists():
        return prompt_path.read_text(encoding='utf-8')
    return f"Prompt file not found: {prompt_path}"