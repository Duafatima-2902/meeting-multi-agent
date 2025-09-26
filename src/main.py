#!/usr/bin/env python
"""
Main entry point for the Meeting → Jira → Code → Specs Agent Workflow
"""

import os
import sys
import json
from pathlib import Path
from dotenv import load_dotenv

from crewai import Crew, Process, LLM

# Import agents
from agents.planner_agent import PlannerAgent
from agents.jira_agent import JiraAgent
from agents.coder_agent import CoderAgent
from agents.specs_agent import SpecsAgent

# Import tasks
from tasks.meeting_to_plan import MeetingToPlanTask
from tasks.plan_to_jira import PlanToJiraTask
from tasks.jira_to_code import JiraToCodeTask
from tasks.code_to_specs import CodeToSpecsTask

# Load environment variables
load_dotenv()

def load_meeting_notes(file_path: str = "data/meeting_notes.txt") -> str:
    """Load meeting notes from file"""
    try:
        with open(file_path, 'r', encoding='utf-8') as file:
            return file.read()
    except FileNotFoundError:
        print(f"Error: Meeting notes file not found at {file_path}")
        sys.exit(1)
    except Exception as e:
        print(f"Error reading meeting notes: {e}")
        sys.exit(1)

def setup_llm() -> LLM:
    """Setup LLM configuration"""
    api_key = os.getenv("GEMINI_API_KEY")
    
    if not api_key:
        print("Error: GEMINI_API_KEY not found in environment variables")
        sys.exit(1)
    
    return LLM(
        model="gemini/gemini-2.5-flash",
        api_key=api_key,
        temperature=0.7,
        verbose=True
    )

def create_crew():
    """Create and configure the crew with all agents and tasks"""
    
    # Setup LLM
    llm = setup_llm()
    
    # Create agents
    planner_agent = PlannerAgent(llm).create_agent()
    jira_agent = JiraAgent(llm).create_agent()
    coder_agent = CoderAgent(llm).create_agent()
    specs_agent = SpecsAgent(llm).create_agent()
    
    # Load meeting notes
    meeting_notes = load_meeting_notes()
    
    # Create tasks
    meeting_to_plan_task = MeetingToPlanTask(planner_agent).create_task(meeting_notes)
    plan_to_jira_task = PlanToJiraTask(jira_agent).create_task()
    jira_to_code_task = JiraToCodeTask(coder_agent).create_task()
    code_to_specs_task = CodeToSpecsTask(specs_agent).create_task()
    
    # Create crew
    crew = Crew(
        agents=[planner_agent, jira_agent, coder_agent, specs_agent],
        tasks=[meeting_to_plan_task, plan_to_jira_task, jira_to_code_task, code_to_specs_task],
        process=Process.sequential,
        verbose=True,
        llm=llm
    )
    
    return crew

def main():
    """Main execution function"""
    print("🚀 Starting Meeting → Jira → Code → Specs Agent Workflow")
    print("=" * 60)
    
    try:
        # Create crew
        crew = create_crew()
        
        # Execute workflow
        print("\n📋 Executing workflow...")
        result = crew.kickoff()
        
        print("\n✅ Workflow completed successfully!")
        print("=" * 60)
        print("📁 Output files created:")
        print("  - outputs/plans/plan.json")
        print("  - outputs/tickets/jira_tickets.json") 
        print("  - outputs/code/")
        print("  - outputs/specs/technical_specifications.md")
        
        return result
        
    except Exception as e:
        print(f"❌ Error during workflow execution: {e}")
        sys.exit(1)

if __name__ == "__main__":
    main()
