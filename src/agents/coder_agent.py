"""
Coder Agent
Implements starter code based on JIRA tickets
"""

from crewai import Agent
from crewai.llm import LLM

class CoderAgent:
    def __init__(self, llm: LLM):
        self.llm = llm
    
    def create_agent(self) -> Agent:
        return Agent(
            role="Senior Software Developer",
            goal="Implement starter code solutions based on JIRA tickets, following best practices and coding standards",
            backstory="""You are a senior full-stack developer with expertise in multiple programming 
            languages and frameworks. You excel at understanding requirements from tickets, designing 
            technical solutions, and implementing clean, maintainable code that meets all acceptance 
            criteria. You prefer Python for implementations but can adapt to other languages as needed.""",
            verbose=True,
            allow_delegation=False,
            llm=self.llm
        )
