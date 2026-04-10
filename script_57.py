llm = ChatOpenAI(
    model="gpt-4-turbo",
    openai_api_key=Config.OPENAI_API_KEY,
    temperature=0.3
)