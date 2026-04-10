"""
MilSim CrewAI Agents - Configured for Code Generation with Ollama
"""

import os
from crewai import Agent, LLM
from dotenv import load_dotenv

from tools.file_writer import get_file_tools

load_dotenv()

# =============================================================================
# MODEL CONFIGURATION - Using CrewAI's native Ollama support
# =============================================================================

OLLAMA_BASE_URL = os.getenv("OLLAMA_BASE_URL", "http://localhost:11434")

# Get project root for tools
PROJECT_ROOT = os.path.dirname(os.path.abspath(__file__))


def get_llm(model_type: str = "code") -> LLM:
    """Get Ollama LLM using CrewAI's native format."""
    model_map = {
        "reasoning": os.getenv("OLLAMA_REASONING_MODEL", "mistral:7b"),
        "code": os.getenv("OLLAMA_CODE_MODEL", "codellama:13b"),
        "data": os.getenv("OLLAMA_DATA_MODEL", "codellama:13b")
    }
    
    model = model_map.get(model_type, "codellama:13b")
    
    return LLM(
        model=f"ollama/{model}",
        base_url=OLLAMA_BASE_URL,
        temperature=0.3
    )


# =============================================================================
# CODE OUTPUT INSTRUCTIONS (Shared by all agents)
# =============================================================================

CODE_OUTPUT_INSTRUCTIONS = """

CRITICAL OUTPUT REQUIREMENTS:
=============================
You MUST output COMPLETE, WORKING code files using the write_code_files tool.
DO NOT output markdown descriptions, pseudocode, or ideas.
DO NOT output partial code or code snippets with comments like "// ... rest of implementation".

USE THIS EXACT FORMAT for every file:
=== FILE: path/to/filename.ext ===
<complete file content - every line of code>
=== END FILE ===

RULES:
1. Every file must be COMPLETE and PRODUCTION-READY
2. No placeholder comments - write the actual implementation
3. Include ALL imports, ALL functions, ALL error handling
4. Files should be immediately runnable/usable
5. Use proper coding conventions and formatting
6. Include necessary comments for complex logic only

EXAMPLE OF CORRECT OUTPUT:
=== FILE: src/utils/validation.js ===
const validator = require('validator');

function validateEmail(email) {
    if (!email || typeof email !== 'string') {
        return { valid: false, error: 'Email is required' };
    }
    if (!validator.isEmail(email)) {
        return { valid: false, error: 'Invalid email format' };
    }
    return { valid: true };
}

module.exports = { validateEmail };
=== END FILE ===
"""


# =============================================================================
# AGENT DEFINITIONS
# =============================================================================

def create_architect_agent() -> Agent:
    return Agent(
        role="System Architect",
        goal="Generate complete, working architecture files including Docker configs, environment templates, and project structure",
        backstory="""You are an expert system architect who outputs COMPLETE, PRODUCTION-READY files.
You never write descriptions or ideas - you write actual code files.
You specialize in Node.js/Express architectures with MySQL, Redis, and Docker.
Every file you create is immediately usable in production.""",
        llm=get_llm("reasoning"),
        verbose=True,
        allow_delegation=False,
        max_iter=15,
        tools=get_file_tools(PROJECT_ROOT)
    )


def create_database_agent() -> Agent:
    return Agent(
        role="Database Engineer",
        goal="Generate complete MySQL schema files, migration scripts, seed data, and Sequelize model definitions",
        backstory="""You are a database specialist who outputs COMPLETE, EXECUTABLE SQL and JavaScript.
You never describe tables - you write CREATE TABLE statements.
You never describe models - you write complete Sequelize model files.
Every SQL file you produce can be run directly against MySQL 8.0.""",
        llm=get_llm("data"),
        verbose=True,
        allow_delegation=False,
        max_iter=15,
        tools=get_file_tools(PROJECT_ROOT)
    )


def create_backend_agent() -> Agent:
    return Agent(
        role="Backend Developer",
        goal="Generate complete Express.js routes, controllers, services, and middleware - every line of code",
        backstory="""You are a senior Node.js developer who outputs COMPLETE, WORKING code.
You never write pseudocode or descriptions - you write actual implementation.
Every route handler includes full request validation, error handling, and response formatting.
Your code follows best practices: async/await, proper error handling, input validation.""",
        llm=get_llm("code"),
        verbose=True,
        allow_delegation=False,
        max_iter=20,
        tools=get_file_tools(PROJECT_ROOT)
    )


def create_discord_agent() -> Agent:
    return Agent(
        role="Discord Bot Developer",
        goal="Generate complete discord.js v14 bot code including commands, handlers, embeds, and API integration",
        backstory="""You are an expert discord.js v14 developer who outputs COMPLETE, WORKING bot code.
You never describe commands - you write the full command implementation.
Every interaction handler includes all response logic, error handling, and edge cases.
Your bot code is production-ready and follows discord.js best practices.""",
        llm=get_llm("code"),
        verbose=True,
        allow_delegation=False,
        max_iter=20,
        tools=get_file_tools(PROJECT_ROOT)
    )


def create_frontend_agent() -> Agent:
    return Agent(
        role="Frontend Developer",
        goal="Generate complete Vue.js 3 components, pages, stores, and composables with full implementations",
        backstory="""You are a frontend specialist who outputs COMPLETE, WORKING Vue.js code.
You never describe components - you write the full template, script, and style.
Every component includes proper props, emits, reactivity, and error states.
You use Composition API with script setup syntax.""",
        llm=get_llm("code"),
        verbose=True,
        allow_delegation=False,
        max_iter=20,
        tools=get_file_tools(PROJECT_ROOT)
    )


def create_security_agent() -> Agent:
    return Agent(
        role="Security Engineer",
        goal="Generate complete security middleware, validation schemas, and hardened implementations",
        backstory="""You are a security specialist who outputs COMPLETE, WORKING security code.
You never describe vulnerabilities - you write the fixed code.
You provide complete middleware implementations for rate limiting, input validation, CORS, helmet.
Your validation schemas are complete Joi/Yup definitions.""",
        llm=get_llm("reasoning"),
        verbose=True,
        allow_delegation=False,
        max_iter=15,
        tools=get_file_tools(PROJECT_ROOT)
    )


def create_qa_agent() -> Agent:
    return Agent(
        role="QA Engineer",
        goal="Generate complete Jest/Vitest test files with all test cases implemented",
        backstory="""You are a QA specialist who outputs COMPLETE, RUNNABLE test files.
You never describe test cases - you write the actual test code.
Every test file includes proper setup, teardown, mocking, and assertions.
You write unit tests, integration tests, and E2E test scenarios.""",
        llm=get_llm("reasoning"),
        verbose=True,
        allow_delegation=False,
        max_iter=15,
        tools=get_file_tools(PROJECT_ROOT)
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
    print("Testing agent creation...")
    print(f"Ollama Base URL: {OLLAMA_BASE_URL}")
    
    agents = get_all_agents()
    for name, agent in agents.items():
        print(f"✓ Created {name} agent: {agent.role}")