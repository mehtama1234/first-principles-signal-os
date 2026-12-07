PYTHON ?= python3

.PHONY: seed api web test check

seed:
	PYTHONPATH=services/api $(PYTHON) -m app.seed

api:
	PYTHONPATH=services/api $(PYTHON) -m uvicorn app.main:app --reload --port 8000

web:
	cd apps/web && npm run dev

test:
	PYTHONPATH=services/api pytest -v services/api/tests/test_api.py

check: test
	cd apps/web && npm run typecheck && npm run build
