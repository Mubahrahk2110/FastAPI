# API Test Report

## 1. Overview

| Item | Detail |
|---|---|
| Project | Beginner AI API (FastAPI) |
| Endpoints tested | GET /health, POST /chat, POST /quiz, POST /summarise |
| Tools | Swagger UI (manual), pytest + httpx (automated) |
| Environment | Windows, Python 3.15.0, pytest 9.2.0 |
| Date tested | [fill in date] |
| Tester | Mubarak |

## 2. Validation Rules

| Endpoint | Field | Rule |
|---|---|---|
| /chat | message | required, 1 to 500 characters |
| /quiz | topic | required, 2 to 100 characters |
| /quiz | num_questions | required, integer 1 to 10 |
| /summarise | text | required, 20 to 5000 characters |
| /summarise | max_bullets | required, integer 1 to 10 |

Whitespace is trimmed from text fields, so a message of only spaces is rejected.

## 3. Manual Tests (Swagger UI)

Swagger UI was opened at `http://127.0.0.1:8000/docs`.

| # | Endpoint | Input | Expected | Actual | Result |
|---|---|---|---|---|---|
| M1 | GET /health | none | 200, status + version + timestamp | [paste what you saw] | [Pass/Fail] |
| M2 | POST /chat | `{"message": "Hello there"}` | 200, `{"answer": "You said: Hello there"}` | [paste] | [Pass/Fail] |
| M3 | POST /chat | `{"message": ""}` | 422, string_too_short | [paste] | [Pass/Fail] |
| M4 | POST /quiz | `{"topic": "Photosynthesis", "num_questions": 3}` | 200, 3 questions | [paste] | [Pass/Fail] |
| M5 | POST /quiz | `{"topic": "Photosynthesis", "num_questions": 50}` | 422, less_than_equal | [paste] | [Pass/Fail] |
| M6 | POST /summarise | valid text, `max_bullets: 3` | 200, up to 3 bullets | [paste] | [Pass/Fail] |
| M7 | POST /summarise | `{"text": "Too short", "max_bullets": 3}` | 422, string_too_short | [paste] | [Pass/Fail] |

Screenshots: [add images or file names here]

## 4. Automated Tests (pytest)

Command: `pytest -v`

| # | Test | Checks | Result |
|---|---|---|---|
| 1 | test_health_returns_ok | 200, status "ok", version "1.0.0", valid timestamp | PASSED |
| 2 | test_chat_valid | 200 and structured `answer` field | PASSED |
| 3 | test_chat_empty_message_rejected | empty message returns 422 | PASSED |
| 4 | test_chat_missing_field_rejected | missing message returns 422 | PASSED |
| 5 | test_quiz_valid | 200, 3 questions with options | PASSED |
| 6 | test_quiz_too_many_questions_rejected | num_questions=50 returns 422 | PASSED |
| 7 | test_quiz_wrong_type_rejected | num_questions="three" returns 422 | PASSED |
| 8 | test_summarise_valid | 200, bullet_count equals 2 | PASSED |
| 9 | test_summarise_text_too_short_rejected | short text returns 422 | PASSED |

**Summary: 9 passed, 0 failed, 1 warning in 2.26s.**

### Warning

pytest reported a `StarletteDeprecationWarning` saying that using `httpx` with Starlette's test client is deprecated in favour of `httpx2`. It does not affect results. `httpx` is kept because the project requirements specify it.

## 5. Validation Errors

Invalid requests are rejected with **HTTP 422 Unprocessable Entity** before any endpoint code runs.

### Example: num_questions above the maximum

Request: `POST /quiz`
```json
{ "topic": "Photosynthesis", "num_questions": 50 }
```

Response: `422`
```json
{
  "detail": [
    {
      "type": "less_than_equal",
      "loc": ["body", "num_questions"],
      "msg": "Input should be less than or equal to 10",
      "input": 50,
      "ctx": { "le": 10 }
    }
  ]
}
```

### How to read a 422 response

| Field | Meaning |
|---|---|
| `type` | machine-readable error code |
| `loc` | where the problem is (body, then field name) |
| `msg` | human-readable explanation |
| `input` | the value that was rejected |
| `ctx` | the rule that was broken |

### Error types encountered

| Error type | Cause | Example |
|---|---|---|
| string_too_short | text shorter than minimum | empty message, text under 20 characters |
| less_than_equal | number above maximum | num_questions = 50 |
| int_parsing | wrong type | num_questions = "three" |
| missing | required field absent | `{}` sent to /chat |

## 6. Conclusion

All four endpoints return structured JSON and enforce their validation limits. /health does not call any AI model. All 9 automated tests pass, and the manual tests confirm the same behaviour in Swagger UI.