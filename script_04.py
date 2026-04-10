from crewai import Agent, Task, Crew

designer = Agent(role="UI Designer", llm="claude-sonnet-4")
developer = Agent(role="Backend Dev", llm="gpt-4")
crew = Crew(agents=[designer, developer])