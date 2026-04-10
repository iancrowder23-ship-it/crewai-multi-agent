# autogen_setup.py
import autogen

config_list = [
    {
        "model": "qwen2.5-coder:32b",
        "base_url": "http://localhost:11434/v1",
        "api_key": "ollama",  # dummy key
    }
]

# Create multiple agents
architect = autogen.AssistantAgent(
    name="Architect",
    llm_config={"config_list": config_list},
    system_message="You design software architecture."
)

coder = autogen.AssistantAgent(
    name="Coder",
    llm_config={"config_list": config_list},
    system_message="You implement code based on designs."
)

reviewer = autogen.AssistantAgent(
    name="Reviewer",
    llm_config={"config_list": config_list},
    system_message="You review code for quality and bugs."
)

user_proxy = autogen.UserProxyAgent(
    name="User",
    human_input_mode="NEVER",
    code_execution_config={"work_dir": "coding"}
)

# Start collaboration
user_proxy.initiate_chat(
    architect,
    message="Create an e-commerce website with React and Node.js"
)