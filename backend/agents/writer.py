from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, SystemMessage
import json
import os

class WriterAgent:
    def __init__(self):
        self.llm = ChatGroq(
            temperature=0.5,
            model_name="llama-3.3-70b-versatile",
            groq_api_key=os.getenv("GROQ_API_KEY")
        )
    
    def generate_report(self, research_data: dict, topic: str) -> dict:
        writing_prompt = f"""
        Based on the research data, create a comprehensive report on: {topic}
        
        Research Data: {json.dumps(research_data, indent=2)}
        
        Create a structured report with:
        
        1. EXECUTIVE SUMMARY
        2. INTRODUCTION
        3. KEY FINDINGS
        4. DETAILED ANALYSIS
        5. CONCLUSION
        6. REFERENCES
        
        Make it professional, well-structured, and informative.
        Include relevant data points and citations.
        """
        
        messages = [
            SystemMessage(content="You are an expert technical writer. Create comprehensive, well-structured reports."),
            HumanMessage(content=writing_prompt)
        ]
        
        response = self.llm.invoke(messages)
        
        return {
            "title": f"Research Report: {topic}",
            "content": response.content,
            "structure": ["executive_summary", "introduction", "key_findings", "detailed_analysis", "conclusion", "references"],
            "sources": research_data["sources"],
            "timestamp": "2024-01-01"  # Would be actual timestamp
        }
