# 🧠 Autonomous Product Analyst AI Agent Suite

*Your AI-powered product analytics team that works 24/7 like a ghost employee 👻📈*

---

### 📌 Overview

This project is a fully autonomous multi-agent product analytics system that observes business data, generates insights, communicates with stakeholders, and continuously improves itself.

It:

* Detects KPI anomalies (revenue drop, churn risk, retention trends)
* Understands customer feedback using embeddings + clustering
* Answers product/business questions using RAG
* Creates dashboards & weekly business reports
* Mails stakeholders automatically
* Learns context over time

---

### 🚀 Key Features

* 🔎 Autonomous analytics & scheduled weekly runs
* 💬 Natural language business Q&A
* 🧩 Multi-agent orchestration using LangGraph
* 🧪 Self-improving sentiment/intent classification
* 📊 Interactive dashboards + automated PDF reports
* 🧠 Memory + vector search for continuous learning
* 🖼️ Multimodal support (screenshots, charts for analysis)
* 🔐 Real product data integration (Stripe, GSheets, CSV via MCP)

---

### 🧠 System Agents

| Agent                  | Responsibilities                                  |
| ---------------------- | ------------------------------------------------- |
| Product Analyst Agent  | Fetches KPIs, detects anomalies, highlights risks |
| Customer Success Agent | Analyzes feedback, clusters pain patterns         |
| Data Scientist Agent   | Trains/fine-tunes models, builds classifiers      |
| CEO Reporter Agent     | Creates investor-ready insights & emails results  |
| Planner Orchestrator   | Coordinates agents & execution flow               |

---

### 🧩 Architecture

```
Users → Planner Agent → Analyst / CS / DS Agents → Insights + Dashboards → Stakeholders
```

(Architecture image placeholder: `/assets/architecture.png`)

---

### ⚙️ Tech Stack

| Layer             | Tools                                 |
| ----------------- | ------------------------------------- |
| Agents & Planning | LangGraph, OpenAI Responses API       |
| ML / NLP          | Embeddings, Fine-tuning, Transformers |
| Vector DB         | ChromaDB                              |
| Database          | PostgreSQL                            |
| Visualization     | Plotly, Streamlit                     |
| Deployment        | Docker, Render/AWS                    |
| Monitoring        | Prometheus + Grafana                  |
| Files & MCP       | Local analytics CSV + product docs    |
| APIs              | Stripe, Amplitude, Google Sheets      |

---

### 📦 Project Structure

```
📂 autonomous-product-analyst/
 ├── agents/
 ├── orchestrator/
 ├── dashboards/
 ├── data/
 ├── models/
 ├── report_scheduler/
 ├── utils/
 ├── streamlit_app.py
 ├── docker-compose.yml
 └── README.md
```

---

### 🧪 Example Query

```python
question = "Why did churn rise last week?"
response = product_brain.ask(question)
print(response)
```

---

### 🏁 Getting Started

#### ✅ Prerequisites

* Python 3.10+
* Docker
* OpenAI API Key

#### ▶️ Run with Docker

```bash
git clone <repo-url>
cd autonomous-product-analyst
docker-compose up --build
```

Access Dashboard: [http://localhost:8501](http://localhost:8501)

---

### 🗺️ Future Enhancements

* LTV prediction module
* UX heatmap anomaly detection
* A/B test insights automation
* Voice-based analytics assistant

---

### 🧑‍💻 Author

**Yashvi Vekariya**
