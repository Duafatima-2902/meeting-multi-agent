"""
Meeting to Plan Task
Converts raw meeting notes into structured project plans
"""

from crewai import Task
import json
import os

class MeetingToPlanTask:
    def __init__(self, agent):
        self.agent = agent
    
    def create_task(self, meeting_notes: str) -> Task:
        return Task(
            description=f"""
            Analyze the following meeting notes and create a structured project plan:
            
            MEETING NOTES:
            {meeting_notes}
            
            Create a comprehensive project plan that includes:
            1. Project overview and objectives
            2. Key decisions made during the meeting
            3. Action items with owners and deadlines
            4. Project requirements and specifications
            5. Timeline and milestones
            6. Resource requirements
            7. Risk assessment and dependencies
            8. Next steps and recommendations
            
            Format the output as a structured JSON that can be easily consumed by the next agent.
            """,
            expected_output="""
            A structured JSON project plan containing:
            - project_overview: Summary of the project
            - key_decisions: List of decisions made
            - action_items: Array of tasks with owners, deadlines, priorities
            - requirements: Technical and functional requirements
            - timeline: Milestones and deadlines
            - resources: Required team members and tools
            - risks: Identified risks and mitigation strategies
            - dependencies: External dependencies and blockers
            """,
            agent=self.agent,
            output_file="outputs/plans/plan.json"
        )
