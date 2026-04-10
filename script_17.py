# Make Claude the manager
crew = Crew(
    agents=[coder, reviewer, documenter],
    tasks=[task2, task3, task4],
    process=Process.hierarchical,
    manager_llm={
        "model": "claude-sonnet-4-5-20250929",
        "api_key": os.environ["ANTHROPIC_API_KEY"]
    },
    verbose=2
)