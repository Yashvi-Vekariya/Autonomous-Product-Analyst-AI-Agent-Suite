import streamlit as st
import requests
import json
import time

# Configure page
st.set_page_config(
    page_title="AI Research Agent",
    page_icon="🔬",
    layout="wide"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 3rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 2rem;
    }
    .report-box {
        background-color: #f0f2f6;
        padding: 2rem;
        border-radius: 10px;
        margin: 1rem 0;
    }
</style>
""", unsafe_allow_html=True)

# Header
st.markdown('<div class="main-header">🔬 AI Research Agent</div>', unsafe_allow_html=True)

# Sidebar for settings
with st.sidebar:
    st.header("Settings")
    user_id = st.text_input("User ID", value="researcher_001")
    research_depth = st.selectbox(
        "Research Depth",
        ["quick", "comprehensive", "deep"],
        index=1
    )
    
    st.header("Memory")
    if st.button("View Research History"):
        try:
            response = requests.get(f"http://localhost:8000/memory/{user_id}")
            if response.status_code == 200:
                memory_data = response.json()
                st.json(memory_data)
        except:
            st.error("Could not fetch memory data")

# Main research interface
col1, col2 = st.columns([2, 1])

with col1:
    st.subheader("Start New Research")
    research_topic = st.text_area(
        "Research Topic",
        placeholder="Enter your research topic (e.g., 'Blockchain consensus algorithms', 'Machine learning in healthcare')",
        height=100
    )
    
    if st.button("Start Research", type="primary"):
        if research_topic:
            with st.spinner("🤖 AI Agents are researching..."):
                try:
                    # Start research
                    response = requests.post(
                        "http://localhost:8000/research",
                        json={
                            "topic": research_topic,
                            "user_id": user_id,
                            "depth": research_depth
                        }
                    )
                    
                    if response.status_code == 200:
                        result = response.json()
                        st.success("Research completed successfully!")
                        
                        # Display report
                        if result.get("report"):
                            report = result["report"]
                            
                            st.subheader(f"📄 {report.get('title', 'Research Report')}")
                            
                            with st.expander("Executive Summary", expanded=True):
                                st.write(report.get("reviewed_content", report.get("content", "")))
                            
                            with st.expander("Sources"):
                                for source in report.get("sources", []):
                                    st.write(f"- {source}")
                    
                    else:
                        st.error(f"Research failed: {response.text}")
                        
                except Exception as e:
                    st.error(f"Error: {str(e)}")
        else:
            st.warning("Please enter a research topic")

with col2:
    st.subheader("Recent Activity")
    st.info("""
    **Agent System Status:**
    - ✅ Planner Agent: Ready
    - ✅ Research Agent: Ready  
    - ✅ Writer Agent: Ready
    - ✅ Reviewer Agent: Ready
    """)
    
    st.subheader("Capabilities")
    st.write("""
    🔍 Web Research
    📚 Academic Papers
    💾 Vector Memory
    📊 Report Generation
    🔍 Quality Review
    """)

# Footer
st.markdown("---")
st.markdown("Built with ❤️ using FastAPI, Streamlit, and Groq AI")