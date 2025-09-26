"""
Specs Agent
Creates technical specifications from implemented code
"""

from crewai import Agent
from crewai.llm import LLM

class SpecsAgent:
    def __init__(self, llm: LLM):
        self.llm = llm
    
    def create_agent(self) -> Agent:
        return Agent(
            role="Technical Documentation Specialist",
            goal="Create comprehensive technical specifications and documentation from implemented code",
            backstory="""You are a technical writer and software architect with extensive experience 
            in creating detailed technical documentation. You excel at analyzing code implementations 
            and translating them into clear, comprehensive specifications that serve as guides for 
            future development, maintenance, and API documentation.""",
            verbose=True,
            allow_delegation=False,
            llm=self.llm
        )
