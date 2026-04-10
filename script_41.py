return Crew(
        agents=agents,
        tasks=tasks,
        process=Process.sequential,
        verbose=verbose,
        memory=False  # Disable memory to avoid embedding requirement
    )