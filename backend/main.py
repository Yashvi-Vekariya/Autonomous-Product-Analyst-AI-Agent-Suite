from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import uvicorn
import os
from dotenv import load_dotenv

from agents.planner import PlannerAgent
from agents.researcher import ResearchAgent
from agents.writer import WriterAgent
from agents.reviewer import ReviewerAgent
from memory.memory_manager import MemoryManager

load_dotenv()

app = FastAPI(title="AI Research Agent", version="1.0.0")

# CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize components
planner = PlannerAgent()
researcher = ResearchAgent()
writer = WriterAgent()
reviewer = ReviewerAgent()
memory = MemoryManager()

class ResearchRequest(BaseModel):
    topic: str
    user_id: str = "default"
    depth: str = "comprehensive"  # quick, comprehensive, deep

class ResearchResponse(BaseModel):
    task_id: str
    status: str
    report: dict = None
    message: str

@app.post("/research", response_model=ResearchResponse)
async def start_research(request: ResearchRequest):
    try:
        # Store user preference
        memory.store_user_preference(request.user_id, {"depth": request.depth})
        
        # Plan the research
        plan = planner.create_plan(request.topic, request.depth)
        
        # Execute research
        research_data = await researcher.execute_research(plan, request.topic)
        
        # Generate report
        report = writer.generate_report(research_data, request.topic)
        
        # Review and improve
        final_report = reviewer.review_report(report)
        
        # Store in memory
        memory.store_research_result(request.user_id, request.topic, final_report)
        
        return ResearchResponse(
            task_id="task_123",
            status="completed",
            report=final_report,
            message="Research completed successfully"
        )
        
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/memory/{user_id}")
async def get_user_memory(user_id: str):
    return memory.get_user_context(user_id)

if __name__ == "__main__":
    uvicorn.run(app, host="0.0.0.0", port=8000)