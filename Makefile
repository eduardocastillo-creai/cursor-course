# Makefile for common development tasks

.PHONY: help build up down logs test lint clean

help: ## Show this help message
	@echo "Available commands:"
	@grep -E '^[a-zA-Z_-]+:.*?## .*$$' $(MAKEFILE_LIST) | awk 'BEGIN {FS = ":.*?## "}; {printf "  \033[36m%-20s\033[0m %s\n", $$1, $$2}'

# Docker commands
build: ## Build Docker images
	docker-compose build

up: ## Start all services
	docker-compose up -d

down: ## Stop all services
	docker-compose down

logs: ## Show logs from all services
	docker-compose logs -f

logs-backend: ## Show backend logs
	docker-compose logs -f backend

logs-frontend: ## Show frontend logs
	docker-compose logs -f frontend

restart: ## Restart all services
	docker-compose restart

# Development commands
dev-backend: ## Start backend in development mode
	cd backend && python main.py

dev-frontend: ## Start frontend in development mode
	cd frontend && pnpm dev

# Testing commands
test-backend: ## Run backend tests
	cd backend && pytest tests/ -v

test-backend-coverage: ## Run backend tests with coverage
	cd backend && pytest tests/ -v --cov=src --cov-report=html

test-frontend: ## Run frontend tests (when configured)
	cd frontend && pnpm test

# Linting commands
lint-backend: ## Lint backend code
	cd backend && flake8 src/ --max-line-length=100 || true
	cd backend && black --check src/ || true
	cd backend && isort --check-only src/ || true

lint-frontend: ## Lint frontend code
	cd frontend && pnpm run lint || true

# Database commands
db-init: ## Initialize database
	cd backend && python -c "from src.shared.database import init_db; init_db()"

db-reset: ## Reset database (WARNING: deletes data)
	rm -f backend/ecommerce.db
	$(MAKE) db-init

# Cleanup commands
clean: ## Remove all containers, volumes, and images
	docker-compose down -v --rmi all

clean-pyc: ## Remove Python cache files
	find . -type d -name __pycache__ -exec rm -r {} + 2>/dev/null || true
	find . -type f -name "*.pyc" -delete
	find . -type f -name "*.pyo" -delete

clean-node: ## Remove node_modules
	find . -type d -name node_modules -prune -exec rm -rf {} + 2>/dev/null || true

clean-all: clean clean-pyc clean-node ## Remove everything (containers, cache, node_modules)

# Production commands
prod-build: ## Build production images
	docker-compose -f docker-compose.yml -f docker-compose.prod.yml build

prod-up: ## Start production services
	docker-compose -f docker-compose.yml -f docker-compose.prod.yml up -d

prod-down: ## Stop production services
	docker-compose -f docker-compose.yml -f docker-compose.prod.yml down

