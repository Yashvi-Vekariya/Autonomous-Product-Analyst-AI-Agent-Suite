import asyncio
from langchain_groq import ChatGroq
from langchain_core.messages import HumanMessage, SystemMessage
from tools.web_search import WebSearchTool
from tools.pdf_parser import PDFParser
from tools.arxiv_search import ArxivTool
from vector_db.chroma_manager import VectorDBManager
import os

class ResearchAgent:
    def __init__(self):
        self.llm = ChatGroq(
            temperature=0.3,
            model_name="mixtral-8x7b-32768",
            groq_api_key=os.getenv("GROQ_API_KEY")
        )
        self.web_search = WebSearchTool()
        self.pdf_parser = PDFParser()
        self.arxiv_tool = ArxivTool()
        self.vector_db = VectorDBManager()
    
    async def execute_research(self, plan: dict, topic: str) -> dict:
        research_data = {
            "topic": topic,
            "sources": [],
            "content": [],
            "key_findings": []
        }
        
        # Web search
        web_results = await self.web_search.search_async(topic, max_results=5)
        research_data["sources"].extend(web_results["sources"])
        research_data["content"].extend(web_results["content"])
        
        # Academic search
        academic_results = self.arxiv_tool.search(topic, max_results=3)
        research_data["sources"].extend(academic_results["sources"])
        research_data["content"].extend(academic_results["content"])
        
        # Process and embed content
        for content in research_data["content"]:
            self.vector_db.add_document(content)
        
        # Extract key findings
        research_data["key_findings"] = await self._extract_key_findings(research_data["content"])
        
        return research_data
    
    async def _extract_key_findings(self, content_list: list) -> list:
        analysis_prompt = f"""
        Analyze the following research content and extract key findings:
        
        Content: {content_list[:3]}  # Limit to first 3 for context
        
        Extract:
        1. Main concepts and definitions
        2. Important facts and statistics
        3. Key insights
        4. Controversial points or debates
        5. Recent developments
        
        Return as a structured list.
        """
        
        messages = [
            SystemMessage(content="You are an expert research analyst. Extract key insights from research content."),
            HumanMessage(content=analysis_prompt)
        ]
        
        response = self.llm.invoke(messages)
        return response.content.split("\n")
