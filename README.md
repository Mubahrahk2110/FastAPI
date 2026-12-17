# Beginner AI API

A small FastAPI backend with four endpoints: `/health`, `/chat`, `/quiz` and `/summarise`.
It uses placeholder logic for now, but the structure is ready for a real AI model to be plugged in later.

## Features

- Clean project structure with one router per endpoint
- Request validation with Pydantic (minimum and maximum limits)
- Structured JSON responses (never plain strings)
- Automated tests with pytest and httpx
- Interactive documentation with Swagger UI

## Project Structure

```
my-api/
├── app/
│   ├── main.py            # creates the app and attaches routers
│   ├── schemas.py         # Pydantic request/response models
│   └── routers/
│       ├── health.py
│       ├── chat.py
│       ├── quiz.py
│       └── summarise.py
├── tests/
│   └── test_api.py
├── docs/
│   └── api-test-report.md
├── pytest.ini
├── requirements.txt
└── README.md
```

## Setup

```bash
# 1. create and activate a virtual environment
python -m venv venv
venv\Scripts\activate          # Windows
source venv/bin/activate       # Mac/Linux

# 2. install dependencies
pip install -r requirements.txt
```

## Run the App

```bash
uvicorn app.main:app --reload
```

- API: http://127.0.0.1:8000
- Swagger UI (interactive docs): http://127.0.0.1:8000/docs

## Run the Tests

```bash
pytest -v
```

## Endpoints

| Method | Path | Purpose | Request body |
|---|---|---|---|
| GET | `/health` | Check the app is running (no AI call) | none |
| POST | `/chat` | Send a message, get an answer | `{"message": "..."}` |
| POST | `/quiz` | Generate quiz questions | `{"topic": "...", "num_questions": 3}` |
| POST | `/summarise` | Summarise text into bullets | `{"text": "...", "max_bullets": 3}` |

### Validation Rules

| Field | Rule |
|---|---|
| `message` | 1 to 500 characters |
| `topic` | 2 to 100 characters |
| `num_questions` | integer from 1 to 10 |
| `text` | 20 to 5000 characters |
| `max_bullets` | integer from 1 to 10 |

Invalid requests return **HTTP 422** with details of what went wrong.

### Example

Request: `POST /quiz`
```json
{ "topic": "Photosynthesis", "num_questions": 2 }
```

Response: `200 OK`
```json
{
  "topic": "Photosynthesis",
  "total_questions": 2,
  "questions": [
    {
      "id": 1,
      "question": "Sample question 1 about Photosynthesis?",
      "options": ["Option A", "Option B", "Option C", "Option D"],
      "correct_answer": "Option A"
    },
    {
      "id": 2,
      "question": "Sample question 2 about Photosynthesis?",
      "options": ["Option A", "Option B", "Option C", "Option D"],
      "correct_answer": "Option A"
    }
  ]
}
```

## Notes

- `/chat`, `/quiz` and `/summarise` currently use placeholder logic.
- A real AI model can be added later without changing request or response shapes.
- Test results are documented in `docs/api-test-report.md`.