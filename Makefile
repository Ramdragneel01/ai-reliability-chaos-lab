.PHONY: test-backend test-frontend lint-backend build-frontend dev-up

test-backend:
	pytest -q backend/tests

test-frontend:
	npm --prefix frontend run test

lint-backend:
	ruff check backend/app backend/tests

build-frontend:
	npm --prefix frontend run build

dev-up:
	docker compose up --build
