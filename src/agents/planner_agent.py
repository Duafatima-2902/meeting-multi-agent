"""
Meeting Planner Agent
Transforms raw meeting notes into structured project plans
"""

from crewai import Agent
from crewai.llm import LLM
import os

class PlannerAgent:
    def __init__(self, llm: LLM):
        self.llm = llm
    
    def create_agent(self) -> Agent:
        return Agent(
            role="Meeting Planner and Project Analyst",
            goal="Transform raw meeting notes into structured project plans with clear tasks, deadlines, and priorities",
            backstory="""You are an experienced project manager and business analyst with expertise in 
            translating unstructured meeting discussions into actionable project plans. You excel at 
            identifying key decisions, action items, dependencies, and creating comprehensive project 
            roadmaps from meeting transcripts.""",
            verbose=True,
            allow_delegation=False,
            llm=self.llm
        )
