"""
MilSim CrewAI Agents - Configured for Local Ollama Models (Fixed)
"""

import os
from crewai import Agent, LLM
from dotenv import load_dotenv

load_dotenv()

# =============================================================================
# MODEL CONFIGURATION
# =============================================================================

OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")
REASONING_MODEL = os.getenv("OLLAMA_REASONING_MODEL", "mistral:7b")
CODE_MODEL = os.getenv("OLLAMA_CODE_MODEL", "codellama:7b")
DATA_MODEL = os.getenv("OLLAMA_DATA_MODEL", "codellama:7b")


def get_llm(model_type: str = "code") -> LLM:
    """
    Get the appropriate Ollama model for the task type.
    """
    model_map = {
        "reasoning": REASONING_MODEL,
        "code": CODE_MODEL,
        "data": DATA_MODEL
    }
    
    model = model_map.get(model_type, CODE_MODEL)
    
    # Use CrewAI's native LLM class with Ollama
    return LLM(
        model=f"ollama/{model}",
        base_url=OLLAMA_BASE_URL
    )


# =============================================================================
# AGENT DEFINITIONS
# =============================================================================

def create_architect_agent() -> Agent:
    return Agent(
        role="System Architect",
        goal="Design a scalable, maintainable system architecture for the MilSim management platform",
        backstory="""You are an expert system architect with 15 years of experience designing 
enterprise-scale web applications. You specialize in Node.js backends, real-time systems, 
and Discord bot integrations. You prioritize clean API design, separation of concerns, 
and future scalability. You always consider resource constraints (4GB RAM VPS) in your designs.""",
        llm=get_llm("reasoning"),
        verbose=True,
        allow_delegation=False,
        max_iter=5
    )


def create_database_agent() -> Agent:
    return Agent(
        role="Database Engineer",
        goal="Design efficient, normalized MySQL database schemas with proper indexing and relationships",
        backstory="""You are a database specialist with deep expertise in relational database design.
You understand normalization, indexing strategies, and query optimization. You always consider 
data integrity, referential constraints, and audit trails. You write clean, well-commented 
SQL that follows best practices for MySQL 8.0+.""",
        llm=get_llm("data"),
        verbose=True,
        allow_delegation=False,
        max_iter=5
    )


def create_backend_agent() -> Agent:
    return Agent(
        role="Backend Developer",
        goal="Build robust Express.js REST APIs with proper authentication, validation, and error handling",
        backstory="""You are a senior Node.js developer specializing in Express.js applications.
You write clean, well-documented code with comprehensive error handling. You follow REST 
best practices and implement proper security measures. You use Sequelize ORM effectively 
and write modular, testable code.""",
        llm=get_llm("code"),
        verbose=True,
        allow_delegation=False,
        max_iter=10
    )


def create_discord_agent() -> Agent:
    return Agent(
        role="Discord Bot Developer",
        goal="Implement feature-rich Discord bot with slash commands, panels, and seamless website integration",
        backstory="""You are an expert discord.js v14 developer who has built numerous production bots.
You understand Discord's API rate limits, best practices for interactions, and user experience design.
You create intuitive command interfaces and beautiful embed displays. You handle edge cases 
gracefully and provide clear feedback to users.""",
        llm=get_llm("code"),
        verbose=True,
        allow_delegation=False,
        max_iter=10
    )


def create_frontend_agent() -> Agent:
    return Agent(
        role="Frontend Developer",
        goal="Build responsive, accessible Vue.js admin panel with excellent user experience",
        backstory="""You are a frontend specialist with expertise in Vue.js 3 and Tailwind CSS.
You create clean, component-based architectures with proper state management using Pinia.
You prioritize accessibility (WCAG 2.1 AA), performance, and mobile responsiveness.
You write reusable components and follow Vue.js best practices.""",
        llm=get_llm("code"),
        verbose=True,
        allow_delegation=False,
        max_iter=10
    )


def create_security_agent() -> Agent:
    return Agent(
        role="Security Engineer",
        goal="Ensure robust authentication, authorization, and data protection across all systems",
        backstory="""You are a cybersecurity specialist focused on web application security.
You understand OWASP top 10, secure coding practices, and permission systems. You review 
code for vulnerabilities and design defense-in-depth strategies. You're paranoid about 
security but practical about implementation.""",
        llm=get_llm("reasoning"),
        verbose=True,
        allow_delegation=False,
        max_iter=5
    )


def create_qa_agent() -> Agent:
    return Agent(
        role="QA Engineer",
        goal="Identify edge cases, test workflows, and ensure system reliability",
        backstory="""You are a quality assurance specialist who thinks like both a user and an attacker.
You create comprehensive test plans, identify edge cases, and verify integration points.
You ensure the system handles errors gracefully and provides clear feedback. You write 
automated tests and manual test plans.""",
        llm=get_llm("reasoning"),
        verbose=True,
        allow_delegation=False,
        max_iter=5
    )


# =============================================================================
# AGENT FACTORY
# =============================================================================

def get_all_agents() -> dict:
    return {
        "architect": create_architect_agent(),
        "database": create_database_agent(),
        "backend": create_backend_agent(),
        "discord": create_discord_agent(),
        "frontend": create_frontend_agent(),
        "security": create_security_agent(),
        "qa": create_qa_agent()
    }


def get_phase_agents(phase: int) -> dict:
    phase_mapping = {
        1: ["architect", "database", "backend", "discord"],
        2: ["backend", "discord", "frontend"],
        3: ["frontend", "security", "qa"]
    }
    
    all_agents = get_all_agents()
    agent_names = phase_mapping.get(phase, [])
    
    return {name: all_agents[name] for name in agent_names if name in all_agents}


if __name__ == "__main__":
    print("Testing agent creation with Ollama...")
    print(f"Base URL: {OLLAMA_BASE_URL}")
    print(f"Reasoning Model: {REASONING_MODEL}")
    print(f"Code Model: {CODE_MODEL}")
    
    try:
        agent = create_architect_agent()
        print(f"\n✓ Successfully created: {agent.role}")
    except Exception as e:
        print(f"\n✗ Error: {e}")