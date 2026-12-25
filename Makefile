PYTHON ?= python3

.PHONY: seed bundle api web test e2e check deploy-pages

seed:
	PYTHONPATH=services/api $(PYTHON) -m app.seed

bundle:
	$(PYTHON) scripts/export_static_bundle.py
	$(PYTHON) scripts/build_guide_from_md.py
	$(PYTHON) scripts/build_md_publications.py
	$(PYTHON) scripts/build_platform_keynote.py
	$(PYTHON) scripts/build_bespoke_deck.py
	$(PYTHON) scripts/build_frontier_keynote.py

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

deploy-pages: check
	@TMP_DIR=$$(mktemp -d) && \
	cp -R apps/web/dist/. "$$TMP_DIR/" && \
	touch "$$TMP_DIR/.nojekyll" && \
	git -C "$$TMP_DIR" init -b gh-pages && \
	git -C "$$TMP_DIR" add -A && \
	git -C "$$TMP_DIR" commit -m "deploy(pages): publish First-Principles Signal OS v2.0" && \
	git -C "$$TMP_DIR" push --force "$$(git remote get-url origin)" gh-pages && \
	rm -rf "$$TMP_DIR"
