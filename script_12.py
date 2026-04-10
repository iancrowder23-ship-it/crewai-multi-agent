import autogen

config_list = autogen.config_list_from_json("OAI_CONFIG_LIST.json")

llm_config = {
    "config_list": config_list,
    "temperature": 0,
}

# Planner agent
planner = autogen.AssistantAgent(
    name="Planner",
    system_message="You are a software architect. Break down coding tasks into clear steps.",
    llm_config=llm_config,
)

# Coder agent
coder = autogen.AssistantAgent(
    name="Coder",
    system_message="You write clean, efficient Python code based on plans provided.",
    llm_config=llm_config,
)

# Code reviewer agent
reviewer = autogen.AssistantAgent(
    name="Reviewer",
    system_message="You review code for bugs, performance issues, and best practices.",
    llm_config=llm_config,
)

# User proxy to execute code
user_proxy = autogen.UserProxyAgent(
    name="Executor",
    human_input_mode="TERMINATE",
    code_execution_config={
        "work_dir": "coding",
        "use_docker": False,
    },
)

# Create group chat
groupchat = autogen.GroupChat(
    agents=[user_proxy, planner, coder, reviewer],
    messages=[],
    max_round=20,
)

# Create manager
manager = autogen.GroupChatManager(groupchat=groupchat, llm_config=llm_config)

# Start the project
user_proxy.initiate_chat(
    manager,
    message="Create a web scraper that extracts article titles from a news website."
)