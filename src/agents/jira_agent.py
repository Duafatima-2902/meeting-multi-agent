"""
JIRA Agent
Converts structured project plans into JIRA tickets with JSON/REST API compatibility
"""

from crewai import Agent
from crewai.llm import LLM

class JiraAgent:
    def __init__(self, llm: LLM):
        self.llm = llm
    
    def create_agent(self) -> Agent:
        return Agent(
            role="JIRA Ticket Management Specialist",
            goal="Convert structured project plans into JIRA tickets with JSON/REST API compatible payloads",
            backstory="""You are a seasoned Agile project manager and JIRA administrator with deep knowledge 
            of ticket creation best practices. You understand how to break down complex requirements into 
            manageable tasks, assign proper story points, set priorities, and create JSON payloads that 
            are compatible with JIRA REST API.""",
            verbose=True,
            allow_delegation=False,
            llm=self.llm
        )
