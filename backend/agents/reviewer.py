from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, SystemMessage
import os

class ReviewerAgent:
    def __init__(self):
        self.llm = ChatGroq(
            temperature=0.3,
            model_name="mixtral-8x7b-32768",
            groq_api_key=os.getenv("GROQ_API_KEY")
        )
    
    def review_report(self, report: dict) -> dict:
        review_prompt = f"""
        Review and improve the following research report:
        
        Report: {report['content']}
        
        Check for:
        1. Factual accuracy
        2. Logical flow
        3. Clarity and readability
        4. Completeness
        5. Potential hallucinations
        
        Provide an improved version with corrections and enhancements.
        """
        
        messages = [
            SystemMessage(content="You are a meticulous editor and fact-checker. Improve reports for accuracy and clarity."),
            HumanMessage(content=review_prompt)
        ]
        
        response = self.llm.invoke(messages)
        
        report["reviewed_content"] = response.content
        report["status"] = "reviewed"
        
        return report
