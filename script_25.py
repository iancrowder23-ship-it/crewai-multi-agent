from crewai import Agent, Crew, Process, Task
from crewai.project import CrewBase, agent, crew, task

@CrewBase
class MultiLlmProjectCrew():
    """MultiLlmProject crew"""
    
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
    def documenter(self) -> Agent:
        return Agent(
            config=self.agents_config['documenter'],
            verbose=True
        )

    @task
    def planning_task(self) -> Task:
        return Task(
            config=self.tasks_config['planning_task']
        )

    @task
    def coding_task(self) -> Task:
        return Task(
            config=self.tasks_config['coding_task']
        )

    @task
    def review_task(self) -> Task:
        return Task(
            config=self.tasks_config['review_task']
        )

    @task
    def documentation_task(self) -> Task:
        return Task(
            config=self.tasks_config['documentation_task']
        )

    @crew
    def crew(self) -> Crew:
        """Creates the MultiLlmProject crew"""
        return Crew(
            agents=self.agents,  # Automatically created by @agent decorator
            tasks=self.tasks,    # Automatically created by @task decorator
            process=Process.sequential,
            verbose=True
        )