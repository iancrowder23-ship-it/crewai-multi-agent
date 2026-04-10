import autogen

config_list = [{"model": "gpt-4o-mini", "api_key": "YOUR_KEY"}]

assistant = autogen.AssistantAgent(
    name="Assistant",
    llm_config={"config_list": config_list}
)

user = autogen.UserProxyAgent(
    name="User",
    code_execution_config={"work_dir": "output"}
)

user.initiate_chat(
    assistant,
    message="Calculate the sum of numbers 1 to 100 using Python."
)