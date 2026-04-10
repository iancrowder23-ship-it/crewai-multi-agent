import autogen

# Configure for Ollama
config_list = [
    {
        "model": "llama3.1",
        "base_url": "http://localhost:11434/v1",
        "api_key": "ollama",  # dummy key, Ollama doesn't need real key
    }
]

assistant = autogen.AssistantAgent(
    name="LocalAssistant",
    llm_config={"config_list": config_list},
)

user_proxy = autogen.UserProxyAgent(
    name="User",
    code_execution_config={"work_dir": "coding"},
)

user_proxy.initiate_chat(
    assistant,
    message="Write a function to sort a list."
)