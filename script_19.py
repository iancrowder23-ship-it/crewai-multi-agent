#!/usr/bin/env python
import sys
import warnings
from multi_llm_project.crew import MultiLlmProjectCrew

warnings.filterwarnings("ignore", category=SyntaxWarning, module="pysbd")

def run():
    """
    Run the crew with a sample project.
    """
    inputs = {
        'project_description': '''
        Create a Python web scraper that:
        - Extracts article titles and summaries from news websites
        - Stores data in a SQLite database
        - Includes error handling for network issues
        - Has a simple CLI interface
        '''
    }
    
    MultiLlmProjectCrew().crew().kickoff(inputs=inputs)

def train():
    """
    Train the crew for a given number of iterations.
    """
    inputs = {
        "project_description": "Sample project for training"
    }
    try:
        MultiLlmProjectCrew().crew().train(
            n_iterations=int(sys.argv[1]),
            filename=sys.argv[2],
            inputs=inputs
        )
    except Exception as e:
        raise Exception(f"An error occurred while training the crew: {e}")

def replay():
    """
    Replay the crew execution from a specific task.
    """
    try:
        MultiLlmProjectCrew().crew().replay(task_id=sys.argv[1])
    except Exception as e:
        raise Exception(f"An error occurred while replaying the crew: {e}")

def test():
    """
    Test the crew execution and returns the results.
    """
    inputs = {
        "project_description": "Test project"
    }
    try:
        MultiLlmProjectCrew().crew().test(
            n_iterations=int(sys.argv[1]),
            openai_model_name=sys.argv[2],
            inputs=inputs
        )
    except Exception as e:
        raise Exception(f"An error occurred while testing the crew: {e}")