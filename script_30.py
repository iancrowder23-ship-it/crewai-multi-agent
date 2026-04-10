from langchain_ollama import ChatOllama
    
    # Force Ollama for manager LLM
    manager_llm = ChatOllama(
        model=os.getenv("OLLAMA_REASONING_MODEL", "mistral:7b"),
        base_url=os.getenv("OLLAMA_BASE_URL", "http://localhost:11434"),
        temperature=0.3
    )
    
    return Crew(
        agents=agents,
        tasks=tasks,
        process=Process.sequential,
        verbose=verbose,
        memory=False,  # Disable memory to avoid embedding issues
        # manager_llm=manager_llm,  # Uncomment if using hierarchical process
        embedder={
            "provider": "ollama",
            "config": {
                "model": "nomic-embed-text",
                "base_url": os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
            }
        }
    )