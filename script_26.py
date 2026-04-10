from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task

@CrewBase
class CodingCrewCrew():
    """Coding crew for software development"""
    
    agents_config = 'config/agents.yaml'
    tasks_config = 'config/tasks.yaml'

    @agent
    def architect(self) -> Agent:
        return Agent(
            config=self.agents_config['architect'],
            verbose=True
        )

    @agent
    def coder(self) -> Agent:
        return Agent(
            config=self.agents_config['coder'],
            verbose=True
        )

    @agent
    def reviewer(self) -> Agent:
        return Agent(
            config=self.agents_config['reviewer'],
            verbose=True
        )

    @agent
    def technical_writer(self) -> Agent:
        return Agent(
            config=self.agents_config['technical_writer'],
            verbose=True
        )

    @task
    def architecture_task(self) -> Task:
        return Task(
            config=self.tasks_config['architecture_task']
        )

    @task
    def implementation_task(self) -> Task:
        return Task(
            config=self.tasks_config['implementation_task']
        )

    @task
    def code_review_task(self) -> Task:
        return Task(
            config=self.tasks_config['code_review_task']
        )

    @task
    def documentation_task(self) -> Task:
        return Task(
            config=self.tasks_config['documentation_task']
        )

    @crew
    def crew(self) -> Crew:
        """Creates the Coding crew"""
        return Crew(
            agents=self.agents,
            tasks=self.tasks,# **COMPLETE CREWAI SETUP - API-ONLY (NO LOCAL SETUP)**

## **Recommended Setup - All API-Based**

**Better Alternative to DeepSeek:** Use **GPT-4o** for coding - it's excellent for code generation and only needs an API key.

**Optimized Role Distribution:**
1. **Claude Sonnet 4.5** → Planning & Architecture (best reasoning)
2. **GPT-4o** → Coding (excellent coder, API only)
3. **GPT-4o** → Code Review (catches bugs well)
4. **Gemini 2.0 Flash** → Documentation (free API, fast)

---

## **Step 1: Install Dependencies**