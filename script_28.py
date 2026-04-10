#!/usr/bin/env python
import sys
from coding_crew.crew import CodingCrewCrew

def run():
    """
    Run the coding crew
    """
    # Example project - change this to your actual project
    inputs = {
        'project_description': '''
        Create a Python command-line tool that:
        - Monitors a folder for new image files
        - Automatically resizes images to specific dimensions
        - Converts images to WebP format for web optimization
        - Saves processed images to an output folder
        - Provides progress feedback and error logging
        - Supports configuration via a simple config file
        '''
    }
    
    print("🚀 Starting Coding Crew...")
    print(f"📋 Project: {inputs['project_description'][:100]}...")
    print("\n" + "="*60 + "\n")
    
    result = CodingCrewCrew().crew().kickoff(inputs=inputs)
    
    print("\n" + "="*60)
    print("✅ CREW COMPLETE!")
    print("="*60)
    
    return result

if __name__ == "__main__":
    run()