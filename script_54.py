#!/usr/bin/env python3
"""
MilSim Unit Management System - CrewAI Build Orchestrator
Phase 0: Foundation & Architecture
"""

from crewai import Crew, Process
from agents import (
    create_architect_agent,
    create_database_agent,
    create_backend_agent,
    create_security_agent,
    create_devops_agent
)
from tasks import create_phase0_tasks
from config import Config
import sys

def print_header(text):
    """Print a formatted header"""
    print("\n" + "="*80)
    print(f"  {text}")
    print("="*80 + "\n")

def print_phase_info():
    """Print Phase 0 information"""
    print_header("MILSIM SYSTEM - PHASE 0: FOUNDATION")
    print(f"Project: {Config.PROJECT_NAME}")
    print(f"Target Scale: {Config.TARGET_SCALE}")
    print(f"VPS Specs: {Config.VPS_SPECS['ram']} RAM, {Config.VPS_SPECS['cpu']}, {Config.VPS_SPECS['storage']}")
    print(f"\nPhase 0 Goal: Architecture & Technical Planning")
    print("This phase will produce:")
    print("  1. Technical Analysis (WebSocket vs Webhook, Resource Allocation)")
    print("  2. System Architecture (Service Design, Data Flow)")
    print("  3. Database Schema (SQL + ERD)")
    print("  4. API Specification (OpenAPI)")
    print("  5. Security Plan (Auth, Permissions, Threats)")
    print(f"\nOutputs will be saved to: {Config.PHASE0_OUTPUT}")

def main():
    """Main orchestrator for Phase 0"""
    
    try:
        print_phase_info()
        
        # Create agents
        print_header("INITIALIZING AGENTS")
        agents = {
            'architect': create_architect_agent(),
            'database': create_database_agent(),
            'backend': create_backend_agent(),
            'security': create_security_agent(),
            'devops': create_devops_agent()
        }
        print("✓ All agents initialized successfully")
        
        # Create tasks
        print_header("CREATING TASKS")
        tasks = create_phase0_tasks(agents)
        print(f"✓ Created {len(tasks)} Phase 0 tasks")
        
        # Create crew
        print_header("ASSEMBLING CREW")
        crew = Crew(
            agents=list(agents.values()),
            tasks=tasks,
            process=Process.sequential,  # Tasks run in order
            verbose=2
        )
        print("✓ Crew assembled and ready")
        
        # Execute
        print_header("EXECUTING PHASE 0")
        print("This may take 10-20 minutes. AI agents are working...\n")
        
        result = crew.kickoff()
        
        # Success
        print_header("PHASE 0 COMPLETE")
        print(f"✓ All deliverables saved to: {Config.PHASE0_OUTPUT}")
        print("\nNext Steps:")
        print("  1. Review all generated documents")
        print("  2. Validate technical decisions")
        print("  3. Check validation/phase0_checklist.md")
        print("  4. Approve to proceed to Phase 1 (Core MVP)")
        
        return 0
        
    except Exception as e:
        print_header("ERROR")
        print(f"❌ Phase 0 failed: {str(e)}")
        print("\nTroubleshooting:")
        print("  - Check API keys in .env file")
        print("  - Verify prompts exist in prompts/ directory")
        print("  - Check agents/tasks are properly configured")
        return 1

if __name__ == "__main__":
    sys.exit(main())