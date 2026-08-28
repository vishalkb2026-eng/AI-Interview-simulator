# Multi-Agent AI Interview Panel Simulator

An evidence-first, multi-agent evaluation platform for technical hiring. Evaluates job candidates against a Job Description and interview transcripts using **four genuinely independent AI agents**, a **multi-turn debate arena**, an **opinion change tracker**, and a **deep synthesis reasoner**.

---

## 🏆 Key Competition Features

1. **Candidate Profile Builder**:
   - Ingests Job Description, Resume, and numbered Interview Transcript.
   - Extracts structured skills matrix, claimed vs verified facts, direct evidence quotes, and material contradictions without making a premature hiring decision.
2. **Four Genuinely Independent AI Agents (Strict Isolation)**:
   - **Technical Agent**: Deep evaluation of Python/FastAPI, RAG/vector search, OCR, React, and production scalability with strict citations.
   - **HR / Culture Agent**: Evaluates communication, honesty, accountability under failure, and blameless post-mortem culture.
   - **Hiring Manager Agent**: Assesses role fit, delivery velocity, ramp-up time, and operational risk.
   - **Skeptic Agent**: Adversarially scrutinizes resume inflation, catches unsupported claims, and highlights resume-vs-interview contradictions.
   - *Executed as 4 separate concurrent LLM calls with zero cross-talk during initial analysis.*
3. **Evidence-First Design & Citation Traceability**:
   - Every claim links to transcript quotes and resume lines.
   - Strictly outputs *"Insufficient evidence"* when data is unaddressed, eliminating hallucinations.
4. **Interactive Multi-Turn Debate Arena**:
   - Agents cross-examine each other's initial conclusions.
   - Skeptic challenges optimistic ratings; Technical/HR agents defend or concede based on counter-evidence.
5. **Deterministic Opinion Change Tracking**:
   - Visual before-and-after stance audit.
   - Explicitly records who triggered the change, what evidence caused the shift, and the agent's updated reasoning.
6. **Holistic Synthesis Reasoner**:
   - Deep reasoning engine that evaluates the entire deliberation trajectory to output `HIRE`, `NO HIRE`, or `NEEDS REVIEW`.
7. **Two-Candidate & Comparative Matrix**:
   - Independently processes Candidate A and Candidate B.
   - Synthesizes a head-to-head comparison matrix across core dimensions.

---

## 🛠️ Architecture & Pipeline Flow

```
INPUT DOCUMENTS (JD, Resumes, Transcripts)
      ↓
DOCUMENT PARSER & NORMALIZER (Line Indexing)
      ↓
CANDIDATE PROFILE BUILDER (Facts, Skills, Contradictions)
      ↓
FOUR INDEPENDENT LLM CALLS (Technical, HR, Hiring Manager, Skeptic)
      ↓
INTERACTIVE DEBATE ARENA (Cross-Examination & Defense)
      ↓
OPINION CHANGE TRACKER (Before vs After Stance Diffing)
      ↓
FINAL DECISION REASONER (Deep Synthesis Verdict)
      ↓
HEAD-TO-HEAD COMPARATIVE MATRIX
```

---

## 🚀 Quickstart Guide

### Prerequisites
- Python 3.10+
- Modern Web Browser (Chrome, Edge, Firefox, Safari)

### Installation
1. Navigate to the project directory:
   ```bash
   cd C:\Users\USER\.gemini\antigravity\scratch\multi-agent-interview-panel
   ```
2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

### Running the Application
Run the startup script:
```bash
python run.py
```
Or double-click `run.bat` on Windows.
The application will launch at `http://127.0.0.1:8000/` and automatically open in your default browser.

---

## ⚙️ LLM Provider Modes

The system supports three LLM operational modes:
1. **Benchmark Mode (Default & Instant)**:
   - Uses the built-in deterministic engine for lightning-fast offline judging and zero API latency.
2. **Google Gemini (Live API)**:
   - Connect via `GEMINI_API_KEY` or the in-app settings modal. Uses `gemini-2.5-flash`.
3. **OpenAI GPT-4o (Live API)**:
   - Connect via `OPENAI_API_KEY` or the in-app settings modal.

---

## 🧪 Running Automated Tests

Run the test suite:
```bash
python -m unittest discover tests
```
Tests verify schema validation, independent LLM execution, debate turn mechanics, opinion change extraction, and REST API endpoints.

---

## 📂 Project Structure

```
multi-agent-interview-panel/
├── backend/
│   ├── app.py                     # FastAPI REST API & SSE server
│   ├── config.py                  # Environment and model configurations
│   ├── models/
│   │   └── schemas.py             # Pydantic schemas for all pipeline data structures
│   ├── pipeline/
│   │   ├── document_parser.py     # Document cleaner & line indexer
│   │   ├── profile_builder.py     # Structured facts & contradictions extractor
│   │   ├── independent_agents.py  # 4 concurrent independent LLM agents
│   │   ├── debate_engine.py       # Multi-turn cross-examination arena
│   │   ├── opinion_tracker.py     # Stance delta & trigger tracking
│   │   ├── final_decision.py      # Holistic synthesis reasoner
│   │   └── orchestrator.py        # End-to-end pipeline coordinator
│   ├── llm/
│   │   ├── llm_client.py          # Unified LLM caller (Gemini / OpenAI / Mock)
│   │   ├── prompts.py             # Strict prompt engineering for personas & debate
│   │   └── mock_engine.py         # High-fidelity benchmark data generator
│   └── data/
│       └── benchmarks/            # Benchmark datasets for JD and Candidates A & B
├── frontend/
│   ├── index.html                 # Judge-friendly web dashboard
│   ├── css/
│   │   └── style.css              # Custom styling, glow effects, badge themes
│   └── js/
│       ├── app.js                 # Event coordinator & stepper controller
│       ├── components.js          # Dynamic UI renderers
│       └── presets.js             # 1-click benchmark preset loader
├── tests/
│   ├── test_pipeline.py           # Pipeline integration & unit tests
│   └── test_api.py                # FastAPI endpoint tests
├── requirements.txt               # Backend dependencies
├── run.py                         # Startup launcher with browser auto-open
├── run.bat                        # Windows 1-click launcher
└── README.md                      # Complete documentation & user manual
```
