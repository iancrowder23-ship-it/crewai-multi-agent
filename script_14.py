config_list = [
    {
        "model": "claude-sonnet-4-5-20250929",
        "api_key": "your-anthropic-key",
        "api_type": "anthropic"
    },
    {
        "model": "llama3.1",
        "base_url": "http://localhost:11434/v1",
        "api_key": "ollama"
    }
]

# Planner uses Claude
planner = autogen.AssistantAgent(
    name="Planner",
    llm_config={"config_list": [config_list[0]]},  # Claude
)

# Coder uses Ollama
coder = autogen.AssistantAgent(
    name="Coder",
    llm_config={"config_list": [config_list[1]]},  # Llama
)