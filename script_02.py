from langgraph.graph import StateGraph

# Define agents that can call different LLMs
frontend_agent = create_agent("claude-sonnet-4")
backend_agent = create_agent("gpt-4")