from crewai import Agent, Task, Crew, Process
import os

# Set your API keys
os.environ["ANTHROPIC_API_KEY"] = "your-claude-key"
os.environ["OPENAI_API_KEY"] = "your-openai-key"

# 1. ARCHITECT (Claude)
architect = Agent(
    role='Software Architect',
    goal='Design robust system architecture and break down requirements',
    backstory='Expert at analyzing requirements and creating detailed technical plans',
    verbose=True,
    llm_config={
        "model": "claude-sonnet-4-5-20250929",
        "api_key": os.environ["ANTHROPIC_API_KEY"],
    }
)

# 2. CODER (DeepSeek via OpenAI-compatible API)
coder = Agent(
    role='Senior Developer',
    goal='Write clean, efficient, and well-structured code',
    backstory='Experienced programmer who implements features according to specifications',
    verbose=True,
    llm_config={
        "model": "deepseek-coder",
        "base_url": "http://localhost:11434/v1",  # or DeepSeek API endpoint
        "api_key": "deepseek-key"
    }
)

# 3. REVIEWER (GPT-4o)
reviewer = Agent(
    role='Code Reviewer',
    goal='Review code for bugs, performance issues, and best practices',
    backstory='Meticulous reviewer who ensures code quality and catches edge cases',
    verbose=True,
    llm_config={
        "model": "gpt-4o",
        "api_key": os.environ["OPENAI_API_KEY"]
    }
)

# 4. DOCUMENTER (Gemini)
documenter = Agent(
    role='Technical Writer',
    goal='Create clear documentation and integration guides',
    backstory='Skilled at explaining technical concepts and creating user-friendly docs',
    verbose=True,
    llm_config={
        "model": "gemini-pro",
        "api_key": os.environ["GEMINI_API_KEY"]
    }
)

# Define Tasks
task1 = Task(
    description='Design a Python web scraper that extracts article titles and summaries from news websites. Create a detailed technical specification.',
    expected_output='Technical specification with architecture, components, and implementation plan',
    agent=architect
)

task2 = Task(
    description='Implement the web scraper based on the technical specification provided.',
    expected_output='Complete, working Python code with proper error handling',
    agent=coder
)

task3 = Task(
    description='Review the implemented code for bugs, performance issues, security concerns, and best practices.',
    expected_output='Code review report with findings and suggested improvements',
    agent=reviewer
)

task4 = Task(
    description='Create comprehensive documentation including setup instructions, usage examples, and API reference.',
    expected_output='Complete documentation in markdown format',
    agent=documenter
)

# Create Crew with Sequential Process
crew = Crew(
    agents=[architect, coder, reviewer, documenter],
    tasks=[task1, task2, task3, task4],
    process=Process.sequential,  # Tasks execute in order
    verbose=2
)

# Execute
result = crew.kickoff()
print(result)