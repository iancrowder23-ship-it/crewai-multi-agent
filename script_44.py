def get_llm(model_type: str = "code"):
    """
    Get the appropriate Ollama model for the task type.
    """
    from langchain_ollama import ChatOllama
    
    model_map = {
        "reasoning": REASONING_MODEL,
        "code": CODE_MODEL,
        "data": DATA_MODEL
    }
    
    model = model_map.get(model_type, CODE_MODEL)
    
    return ChatOllama(
        model=model,
        base_url=OLLAMA_BASE_URL,
        temperature=0.7
    )