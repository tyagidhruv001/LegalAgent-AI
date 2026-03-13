Project: LegalAgent - AI Legal Research Assistant

Features
- Retrieval-Augmented Generation
- Legal document search using FAISS
- Local LLM inference using Ollama
- Agentic reasoning pipeline
- Explainable reasoning trace

Architecture
User Query
 ↓
Query Classifier Agent
 ↓
Legal Retrieval Agent
 ↓
Legal Analysis Agent
 ↓
Response Generation Agent

Agent Reasoning Trace
---------------------
Step 1: Query classified as CASE_SUMMARY
Step 2: Retrieved 3 legal chunks
Step 3: Analyzed legal context
Step 4: Generated final response

Mode: CASE_SUMMARY

Answer:
[legal explanation]

Source Cases:
- Centre_For_Public_Interest_Litigation_vs_Union_Of_India

Tech Stack
Python
FAISS
SentenceTransformers
Ollama
FastAPI 