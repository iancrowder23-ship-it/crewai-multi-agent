# crew_setup.py
from crewai import Agent, Task, Crew
from langchain_community.llms import Ollama

# Define multiple local models
architect = Ollama(model="qwen2.5-coder:32b")
developer = Ollama(model="deepseek-coder-v2:16b")
reviewer = Ollama(model="codellama:34b")

# Create agents
architect_agent = Agent(
    role="Software Architect",
    goal="Design system architecture and file structure",
    backstory="Expert in system design and best practices",
    llm=architect,
    verbose=True
)

developer_agent = Agent(
    role="Developer",
    goal="Implement code based on architecture",
    backstory="Skilled full-stack developer",
    llm=developer,
    verbose=True
)

reviewer_agent = Agent(
    role="Code Reviewer",
    goal="Review code for bugs and improvements",
    backstory="Senior developer with focus on code quality",
    llm=reviewer,
    verbose=True
)

# Create tasks
task1 = Task(
    description="Design a user authentication system with JWT",
    agent=architect_agent,
    expected_output="Architecture document and file structure"
)

task2 = Task(
    description="Implement the authentication system",
    agent=developer_agent,
    expected_output="Working code files"
)

task3 = Task(
    description="Review the authentication code",
    agent=reviewer_agent,
    expected_output="Code review with suggestions"
)

# Run the crew
crew = Crew(
    agents=[architect_agent, developer_agent, reviewer_agent],
    tasks=[task1, task2, task3],
    verbose=True
)

result = crew.kickoff()