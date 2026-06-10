# Agent Conversation Data Studio

Portfolio and practice project for Turing-style Agent Completion data generation work. It helps create, review, validate, and export high-quality multi-turn conversations where an assistant uses function-calling tools such as calendar, email, maps, and drive.

## Why This Matches The Role

The role is about simulating realistic user/assistant conversations, deciding when tools are needed, writing correct JSON-style function calls, handling infeasible tasks, and following strict quality guidelines. This project demonstrates exactly that.

## Tech Stack

- Python + FastAPI: conversation generator, tool simulator, validation API.
- JavaScript: reviewer CLI for dataset scoring.
- Java: standalone quality validator for dataset structure.
- GitHub Actions: CI checks for Python, JavaScript, and Java source.

## Project Structure

agent-conversation-data-studio/
  app/                 Python FastAPI backend
  data/                sample conversation dataset
  web/src/             JavaScript reviewer CLI
  java-validator/      Java dataset validator
  tests/               Python tests
  docs/                scratch learning guide

## Run Backend

python3 -m venv .venv
source .venv/bin/activate
pip install -e ".[dev]"
uvicorn app.main:app --reload

Open:

- API docs: http://127.0.0.1:8000/docs
- Health: http://127.0.0.1:8000/api/v1/health

## Published Container

```bash
docker pull ghcr.io/krishnabyf/agent-conversation-data-studio:0.1.0
docker run --rm -p 8000:8000 \
  ghcr.io/krishnabyf/agent-conversation-data-studio:0.1.0
```

## Generate A Conversation

curl -X POST http://127.0.0.1:8000/api/v1/conversations   -H "Content-Type: application/json"   -d '{"scenario_type":"feasible","user_goal":"Schedule a sync with Maya and email her confirmation."}'

## Validate A Dataset

Python tests:

pytest
ruff check .

JavaScript reviewer:

npm test
npm run review

Java validator:

javac java-validator/src/com/krishna/acvalidator/ConversationQualityValidator.java
java -cp java-validator/src com.krishna.acvalidator.ConversationQualityValidator data/sample_conversations.json

## What To Practice

1. Write a user goal.
2. Identify missing information.
3. Decide which tool is needed.
4. Write tool arguments as valid JSON.
5. Simulate the tool result.
6. Make the assistant use that result naturally.
7. Add evaluation notes explaining why the conversation is high quality.

See docs/practice-from-scratch.md for a complete beginner-to-job workflow.

## Author

Krishna Mankali

## License

MIT
