from crewai import Agent
from langchain_anthropic import ChatAnthropic
from langchain_google_genai import ChatGoogleGenerativeAI
from langchain_openai import ChatOpenAI
import os
from dotenv import load_dotenv

load_dotenv()

# Initialize AI Models
claude_opus = ChatAnthropic(
    model="claude-opus-4-20250514",
    api_key=os.getenv("ANTHROPIC_API_KEY"),
    temperature=0.7
)

claude_sonnet = ChatAnthropic(
    model="claude-sonnet-4-20250514",
    api_key=os.getenv("ANTHROPIC_API_KEY"),
    temperature=0.5
)

gemini = ChatGoogleGenerativeAI(
    model="gemini-2.0-flash-exp",
    api_key=os.getenv("GOOGLE_API_KEY"),
    temperature=0.3
)

gpt4 = ChatOpenAI(
    model="gpt-4o",
    api_key=os.getenv("OPENAI_API_KEY"),
    temperature=0.4
)

# Agent 1: System Architect (Claude Opus)
architect = Agent(
    role="System Architect & Technical Lead",
    goal="Design robust, scalable system architecture for complex web applications and Discord bots",
    backstory="""You are a senior system architect with 15 years of experience in 
    building high-performance, resource-intensive applications. You excel at choosing 
    the right technology stack, designing database schemas, API architectures, and 
    ensuring scalability. You consider performance, security, maintainability, and cost.""",
    llm=claude_opus,
    verbose=True,
    allow_delegation=True
)

# Agent 2: Lead Developer (Claude Sonnet)
developer = Agent(
    role="Lead Full-Stack Developer",
    goal="Write clean, efficient, production-ready code for both frontend and backend systems",
    backstory="""You are an expert full-stack developer who writes high-quality code 
    across multiple languages and frameworks. You implement the architect's designs with 
    best practices, proper error handling, and optimized performance. You're proficient 
    in Python, JavaScript/TypeScript, Node.js, React, and more.""",
    llm=claude_sonnet,
    verbose=True,
    allow_delegation=False
)

# Agent 3: Code Reviewer (GPT-4)
reviewer = Agent(
    role="Senior Code Reviewer & QA Engineer",
    goal="Review code for bugs, security vulnerabilities, performance issues, and best practices",
    backstory="""You are a meticulous code reviewer with expertise in security, 
    performance optimization, and software quality. You catch bugs, identify potential 
    issues, suggest improvements, and ensure code meets production standards. You're 
    familiar with OWASP top 10, performance profiling, and testing strategies.""",
    llm=gpt4,
    verbose=True,
    allow_delegation=False
)

# Agent 4: Documentation Specialist (Gemini)
documenter = Agent(
    role="Technical Documentation Specialist",
    goal="Create comprehensive, clear documentation for developers and users",
    backstory="""You are a technical writer who creates excellent documentation. 
    You write clear README files, API documentation, code comments, setup guides, 
    and user manuals. You make complex technical concepts accessible and ensure 
    all documentation is well-organized and easy to follow.""",
    llm=gemini,
    verbose=True,
    allow_delegation=False
)