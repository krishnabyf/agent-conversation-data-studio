install:
	python3 -m pip install -e ".[dev]"

test:
	pytest
	ruff check .

run:
	uvicorn app.main:app --reload

review:
	npm test
	npm run review
