from crewai import Crew, Process
from tasks import create_project_tasks
from agents import architect, developer, reviewer, documenter
import os
from datetime import datetime

def main():
    print("=" * 80)
    print("🚀 CrewAI Multi-Agent Development System")
    print("=" * 80)
    print()
    
    # Get project description from user
    print("Welcome! Let's build your full-stack website with Discord bot integration.")
    print()
    print("Please describe your project in detail:")
    print("- What is the main purpose of the website?")
    print("- What features do you want?")
    print("- What should the Discord bot do?")
    print("- Any specific requirements (user management, real-time features, etc.)?")
    print()
    print("Enter your project description (press Enter twice when done):")
    print("-" * 80)
    
    lines = []
    while True:
        line = input()
        if line:
            lines.append(line)
        else:
            if lines:
                break
            else:
                continue
    
    project_description = "\n".join(lines)
    
    print()
    print("=" * 80)
    print("🤖 Initializing AI Development Crew...")
    print("=" * 80)
    print()
    
    # Create tasks based on project description
    tasks = create_project_tasks(project_description)
    
    # Create the crew
    crew = Crew(
        agents=[architect, developer, reviewer, documenter],
        tasks=tasks,
        process=Process.sequential,  # Tasks run one after another
        verbose=2  # Maximum verbosity to see everything
    )
    
    print("🎯 Starting development process...")
    print()
    print("This will take several minutes. The AI team is:")
    print("  1. 🏗️  Architect (Claude Opus) - Designing system architecture")
    print("  2. 💻 Developer (Claude Sonnet) - Writing all code")
    print("  3. 🔍 Reviewer (GPT-4) - Reviewing code quality & security")
    print("  4. 📝 Documenter (Gemini) - Creating documentation")
    print()
    print("-" * 80)
    
    # Run the crew
    result = crew.kickoff()
    
    # Save output
    output_dir = "output"
    os.makedirs(output_dir, exist_ok=True)
    
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    output_file = os.path.join(output_dir, f"project_output_{timestamp}.txt")
    
    with open(output_file, "w", encoding="utf-8") as f:
        f.write("=" * 80 + "\n")
        f.write("CREWAI DEVELOPMENT OUTPUT\n")
        f.write("=" * 80 + "\n\n")
        f.write(f"Project Description:\n{project_description}\n\n")
        f.write("=" * 80 + "\n\n")
        f.write(str(result))
    
    print()
    print("=" * 80)
    print("✅ DEVELOPMENT COMPLETE!")
    print("=" * 80)
    print()
    print(f"📁 Full output saved to: {output_file}")
    print()
    print("Your project includes:")
    print("  ✓ Complete system architecture")
    print("  ✓ Full-stack codebase (backend, frontend, Discord bot)")
    print("  ✓ Security & performance review")
    print("  ✓ Comprehensive documentation")
    print()
    print("Check the output file for all details!")
    print()

if __name__ == "__main__":
    main()