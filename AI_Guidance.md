# AI Usage & Guidance Documentation

## 1. AI Tools Used
- OpenAI API (GPT model) for PRD generation
- ChatGPT for design assistance and structure refinement

## 2. Purpose of AI in This Project
AI is used to:
- Generate structured Product Requirement Documents
- Improve clarity and formatting
- Assist in content generation based on user input

## 3. Prompting Strategy

### Base Prompt Structure
The backend constructs prompts in the following format:

"You are a senior product manager. Generate a structured Product Requirement Document for the following product idea: {user_input}"

The model is instructed to:
- Follow standard PRD structure
- Include sections like Overview, Objectives, Features, Technical Requirements
- Keep output structured and readable

## 4. Constraints
- No sensitive or confidential data is used
- No employer-owned code or prompts reused
- API keys are stored in environment variables (.env)
- .env file is excluded via .gitignore

## 5. Coding Standards
- Backend: Python (Flask) RESTful API structure
- Frontend: React functional components
- Clean folder separation (frontend/backend)
- Environment variables for secrets
- Modular code organization

## 6. Risks & Mitigation
| Risk | Mitigation |
|------|------------|
| API key exposure | Stored in .env, excluded via .gitignore |
| Hallucinated outputs | Prompt constraints and structured formatting |
| Long responses | Controlled via token limits |

## 7. Future Improvements
- Add database storage for generated PRDs
- Add user authentication
- Add version history for generated documents
- Improve prompt tuning

---

This document outlines responsible AI usage and development standards followed in this assessment.