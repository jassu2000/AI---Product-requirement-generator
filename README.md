# Product Requirement Generator – AI-Powered PRD Generator

## 🚀 Overview

Product Requirement Generator is a lightweight full-stack application that helps early-stage founders convert raw product ideas into structured Product Requirement Documents (PRDs).

The system generates structured PRDs including:

- Problem Statement
- Target User
- Features (with priority)
- Success Metrics
- Version History per product

This project demonstrates product thinking, structured AI abstraction, clean backend architecture, and relational modeling.

---

## 🧠 Problem

Early-stage founders and product teams often struggle to transform high-level ideas into structured and actionable Product Requirement Documents (PRDs).

This leads to:
- Scope ambiguity
- Unclear feature prioritization
- Misalignment between stakeholders
- Poor execution planning

---

## 💡 Solution

Product Requirement Generator allows users to:

1. Enter a product name
2. Describe their product idea
3. Generate a structured PRD
4. Automatically version each generated PRD
5. Review and switch between previous versions

The system enforces structured output to simulate AI-generated product documentation.

---

## 🏗️ Architecture

### Backend
- Python
- Flask
- SQLAlchemy
- SQLite (relational database)
- Service-layer AI abstraction

### Frontend
- React (Create React App)
- Fetch API
- Functional components with Hooks

### Database Design

Two relational tables:

**products**
- id
- name
- created_at

**prds**
- id
- product_id (FK)
- version
- idea_input
- problem_statement
- target_user
- features (JSON)
- metrics (JSON)
- created_at

Version number increments automatically per product.

---

## 🤖 AI Architecture

AI logic is abstracted in:

```
backend/services/ai_service.py
```

This design allows easy swapping of AI providers without modifying route logic.

In production, this layer can integrate:
- OpenAI API
- HuggingFace models
- Local LLM (Ollama)

For assessment stability and deterministic behavior, a structured mock generator is implemented.

The system enforces a strict JSON schema:

```
{
  "problem_statement": string,
  "target_user": string,
  "features": [
    { "name": string, "description": string, "priority": string }
  ],
  "metrics": [
    { "name": string, "success_criteria": string }
  ]
}
```

This demonstrates schema thinking and structured output design.


---

## ⚖️ Key Design Decisions

- **Relational database** used to enforce structured versioning.
- **Service layer abstraction** separates business logic from routing.
- **Mock AI implementation** ensures stability without external dependencies.
- **Schema-driven output** mimics production AI enforcement patterns.
- **Minimal UI design** prioritizes clarity over styling complexity.
---

## 📦 How to Run

### Backend

```
cd backend
python -m venv venv
venv\Scripts\activate   (Windows)
source venv/bin/activate (Mac/Linux)

pip install -r requirements.txt
python app.py
```

Runs on:
```
http://127.0.0.1:5000
```

### Frontend

```
cd frontend
npm install
npm start
```

Runs on:
```
http://localhost:3000
```

---

## 🎯 Why This Project

This project was intentionally scoped to demonstrate:

- 0→1 product thinking
- Structured documentation generation
- Clean full-stack architecture
- AI abstraction maturity
- Version control modeling
- Clear tradeoff reasoning

The goal was not to build a large system, but a focused, well-architected MVP.

---

Built for assessment purposes.
