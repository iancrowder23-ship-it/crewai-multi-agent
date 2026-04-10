def run():
    """
    Run the crew.
    """
    inputs = {
        'topic': 'Create a Python CLI tool that converts CSV files to JSON'
    }
    
    result = MultiLlmProjectCrew().crew().kickoff(inputs=inputs)
    print("\n\n========================")
    print("## Final Result:")
    print("========================\n")
    print(result)
    return result