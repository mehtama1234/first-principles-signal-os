PYTHON ?= python3

.PHONY: seed bundle api web test e2e check

seed:
	PYTHONPATH=services/api $(PYTHON) -m app.seed

bundle:
	$(PYTHON) scripts/export_static_bundle.py

api:
	PYTHONPATH=services/api $(PYTHON) -m uvicorn app.main:app --reload --port 8000

web:
	cd apps/web && npm run dev

test:
	PYTHONPATH=services/api pytest -v services/api/tests/test_api.py

e2e:
	$(PYTHON) scripts/verify_e2e.py

check: test
	cd apps/web && npm run typecheck && npm run build
	$(PYTHON) scripts/verify_e2e.py
