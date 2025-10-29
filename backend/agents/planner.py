from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, SystemMessage
import json
import os

class PlannerAgent:
    def __init__(self):
        self.llm = ChatGroq(
            temperature=0.7,
            model_name="llama-3.3-70b-versatile",
            groq_api_key=os.getenv("GROQ_API_KEY")
        )
    
    def create_plan(self, topic: str, depth: str) -> dict:
        planning_prompt = f"""
        As an AI Research Planner, create a comprehensive research plan for: {topic}
        
        Depth Level: {depth}
        
        Create a step-by-step plan including:
        1. Information gathering sources
        2. Key aspects to research
        3. Analysis requirements
        4. Output structure
        
        Return JSON format with:
        - objectives
        - tasks
        - sources
        - deliverables
        """
        
        messages = [
            SystemMessage(content="You are an expert research planner. Create detailed, actionable research plans."),
            HumanMessage(content=planning_prompt)
        ]
        
        response = self.llm.invoke(messages)
        return self._parse_plan_response(response.content)
    
    def _parse_plan_response(self, response: str) -> dict:
        try:
            return json.loads(response)
        except:
            # Fallback if JSON parsing fails
            return {
                "objectives": ["Gather comprehensive information about the topic"],
                "tasks": ["Web research", "Academic paper search", "Data analysis"],
                "sources": ["web", "academic"],
                "deliverables": ["research_report"]
            }
