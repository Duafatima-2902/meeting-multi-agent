"""
JIRA to Code Task
Implements starter code based on JIRA tickets
"""

from crewai import Task

class JiraToCodeTask:
    def __init__(self, agent):
        self.agent = agent
    
    def create_task(self) -> Task:
        return Task(
            description="""
            Review the JIRA tickets from the previous task and implement starter code solutions.
            
            For each JIRA ticket, create:
            1. Python code files with proper structure
            2. Configuration files and dependencies (requirements.txt, etc.)
            3. Unit tests for the implemented functionality
            4. Error handling and validation
            5. Code comments and documentation
            6. README with setup instructions
            7. Any necessary database schemas or migrations
            
            Focus on creating production-ready starter code that can be extended.
            Follow Python best practices and include proper error handling.
            """,
            expected_output="""
            Complete code implementation including:
            - Python source files with proper structure and imports
            - requirements.txt with all dependencies
            - Unit tests with pytest
            - Configuration files (config.py, .env.example)
            - Database models and migrations if needed
            - API endpoints and routes if applicable
            - Error handling and validation
            - Comprehensive README.md with setup instructions
            - Code comments explaining complex logic
            
            All files should be properly organized in a logical directory structure.
            """,
            agent=self.agent,
            output_file="outputs/code/"
        )
