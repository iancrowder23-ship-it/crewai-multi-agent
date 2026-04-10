import autogen

# Load config
config_list = autogen.config_list_from_json("OAI_CONFIG_LIST.json")

# Create an assistant agent
assistant = autogen.AssistantAgent(
    name="Assistant",
    llm_config={
        "config_list": config_list,
        "temperature": 0,
    }
)

# Create a user proxy agent (represents you)
user_proxy = autogen.UserProxyAgent(
    name="User",
    human_input_mode="NEVER",  # or "ALWAYS" for human-in-the-loop
    max_consecutive_auto_reply=10,
    code_execution_config={"work_dir": "coding", "use_docker": False}
)

# Start conversation
user_proxy.initiate_chat(
    assistant,
    message="Write a Python function to calculate fibonacci numbers."
)