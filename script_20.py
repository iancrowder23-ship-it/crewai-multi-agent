from crewai import Agent, Crew, Process, Task, LLM
from crewai.project import CrewBase, agent, crew, task

@CrewBase
class MultiLlmProjectCrew():
    """MultiLlmProject crew"""

    @agent
    def architect(self) -> Agent:
        return Agent(
            config=self.agents_config['architect'],
            llm=LLM(
                model="anthropic/claude-sonnet-4-5-20250929",
                temperature=0.3
            )
        )

    @agent
    def coder(self) -> Agent:
        return Agent(
            config=self.agents_config['coder'],
            llm=LLM(
                model="ollama/deepseek-coder",
                base_url="http://localhost:11434"
            )
        )

    @agent
    def reviewer(self) -> Agent:
        return Agent(
            config=self.agents_config['reviewer'],
            llm=LLM(
                model="openai/gpt-4o",
                temperature=0.2
            )
        )

    @agent
    def documenter(self) -> Agent:
        return Agent(
            config=self.agents_config['documenter'],
            llm=LLM(
                model="google/gemini-2.0-flash",
                temperature=0.5
            )
        )

    @task
    def planning_task(self) -> Task:
        return Task(
            config=self.tasks_config['planning_task'],
        )

    @task
    def coding_task(self) -> Task:
        return Task(
            config=self.tasks_config['coding_task'],
        )

    @task
    def review_task(self) -> Task:
        return Task(
            config=self.tasks_config['review_task'],
        )

    @task
    def documentation_task(self) -> Task:
        return Task(
            config=self.tasks_config['documentation_task'],
        )

    @crew
    def crew(self) -> Crew:
        """Creates the MultiLlmProject crew"""
        return Crew(
            agents=self.agents,
            tasks=self.tasks,
            process=Process.sequential,  # Tasks run in order
            verbose=True,
        )