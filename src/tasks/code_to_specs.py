"""
Code to Specs Task
Creates technical specifications from implemented code
"""

from crewai import Task

class CodeToSpecsTask:
    def __init__(self, agent):
        self.agent = agent
    
    def create_task(self) -> Task:
        return Task(
            description="""
            Review the implemented code from the previous task and create comprehensive technical specifications.
            
            Analyze the codebase and create detailed documentation including:
            1. Technical specification document
            2. API documentation with endpoints and examples
            3. Architecture overview and system design
            4. Database schema documentation
            5. Deployment and configuration guide
            6. Testing strategy and procedures
            7. Maintenance and troubleshooting guide
            8. Future enhancement recommendations
            
            Create professional documentation that serves as a reference for future development and maintenance.
            """,
            expected_output="""
            Comprehensive technical documentation including:
            - Technical specification document (markdown format)
            - API documentation with request/response examples
            - Architecture diagrams and system design overview
            - Database schema documentation
            - Deployment guide with step-by-step instructions
            - Configuration guide for different environments
            - Testing strategy and test coverage information
            - Maintenance procedures and troubleshooting guide
            - Security considerations and best practices
            - Future enhancement roadmap
            
            All documentation should be in markdown format and professionally formatted.
            """,
            agent=self.agent,
            output_file="outputs/specs/technical_specifications.md"
        )
