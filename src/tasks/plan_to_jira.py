"""
Plan to JIRA Task
Converts structured project plans into JIRA tickets
"""

from crewai import Task

class PlanToJiraTask:
    def __init__(self, agent):
        self.agent = agent
    
    def create_task(self) -> Task:
        return Task(
            description="""
            Review the structured project plan from the previous task and create comprehensive JIRA tickets.
            
            For each action item and requirement in the project plan, create corresponding JIRA tickets with:
            1. Proper ticket types (Epic, Story, Task, Bug, etc.)
            2. Clear titles and descriptions
            3. Priority levels (Critical, High, Medium, Low)
            4. Story points estimation
            5. Acceptance criteria
            6. Dependencies between tickets
            7. Assignee recommendations
            8. Labels and components
            9. Due dates
            
            Format the output as JSON payloads that are compatible with JIRA REST API.
            Each ticket should be a valid JSON object that can be sent to JIRA's create issue endpoint.
            """,
            expected_output="""
            A JSON array of JIRA ticket objects, each containing:
            - fields: Object with JIRA fields like summary, description, issuetype, priority, etc.
            - customfield_*: Any custom fields if applicable
            - components: Array of component names
            - labels: Array of label strings
            - assignee: Assignee information
            - duedate: Due date in YYYY-MM-DD format
            
            Example structure:
            [
                {
                    "fields": {
                        "project": {"key": "PROJ"},
                        "summary": "Ticket Title",
                        "description": "Detailed description",
                        "issuetype": {"name": "Story"},
                        "priority": {"name": "High"},
                        "customfield_10002": 5,  // Story points
                        "components": [{"name": "Backend"}],
                        "labels": ["authentication", "security"]
                    }
                }
            ]
            """,
            agent=self.agent,
            output_file="outputs/tickets/jira_tickets.json"
        )
