from autogen import AssistantAgent, UserProxyAgent

frontend_dev = AssistantAgent("frontend", llm_config={"model": "claude-sonnet-4"})
backend_dev = AssistantAgent("backend", llm_config={"model": "gpt-4"})