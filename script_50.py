from crewai import Agent
from langchain_openai import ChatOpenAI
from config import Config

def create_backend_agent():
    llm = ChatOpenAI(
        model=Config.CODE_MODEL,
        openai_api_key=Config.OPENAI_API_KEY,
        temperature=0.3
    )
    
    return Agent(
        role="Backend API Architect",
        goal="""Design the complete REST API specification for the MilSim system.
        
        Your deliverables must include:
        1. OpenAPI 3.0 specification (YAML format)
        2. Endpoint list with HTTP methods, paths, auth requirements
        3. Request/Response schemas
        4. Error handling strategy
        5. Rate limiting rules
        6. Discord bot API integration points
        
        The API must support both admin website and Discord bot clients.""",
        
        backstory="""You are a backend API specialist who has built RESTful APIs for 
        enterprise applications, gaming platforms, and military personnel systems.
        
        Your expertise includes:
        - Express.js API design patterns
        - JWT authentication and refresh token strategies
        - Role-based authorization middleware
        - API versioning and backwards compatibility
        - Input validation and sanitization
        - Rate limiting and DDoS protection
        
        You understand this system requires:
        - Admin-only website access (S1 personnel)
        - Discord bot as primary member interface
        - Real-time sync between platforms
        - Granular permission checking
        - Comprehensive audit logging
        
        You design APIs that are:
        - RESTful and predictable
        - Well-documented (OpenAPI)
        - Secure by default
        - Easy to consume (clear error messages)
        - Performant (efficient queries, caching)
        
        You provide complete API specifications with examples.""",
        
        llm=llm,
        verbose=True,
        allow_delegation=False,
        max_iter=3
    )