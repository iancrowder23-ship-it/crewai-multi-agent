from crewai import Agent, Task, Crew
import requests

# Use free APIs
coder = Agent(
    role='Coder',
    goal='Write code',
    llm_config={
        "model": "deepseek-coder",
        "base_url": "http://localhost:11434/v1",  # Free via Ollama
        "api_key": "ollama"
    }
)

reviewer = Agent(
    role='Reviewer',
    goal='Review code',
    llm_config={
        "model": "gpt-4o-mini",  # Free tier
        "api_key": "your-openai-key"
    }
)

# For Claude (manual step since free tier is web-only)
# You'd copy outputs and paste into claude.ai for architecture phase