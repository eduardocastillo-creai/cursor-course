# Getting Started Guide

## Prerequisites

- **Node.js**: 18.x or higher
- **Python**: 3.11 or higher
- **pnpm**: 8.x or higher (or npm)
- **Docker**: For containerized development (optional)

## Quick Start

### 1. Clone the Repository

```bash
git clone <repository-url>
cd cursor-project
```

### 2. Backend Setup

```bash
cd backend

# Create virtual environment
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Initialize database
python -c "from src.shared.database import init_db; init_db()"

# Run development server
python main.py
```

Backend will be available at `http://localhost:8000`

### 3. Frontend Setup

```bash
cd frontend

# Install dependencies
pnpm install

# Start development server
pnpm dev
```

Frontend will be available at `http://localhost:3000`

### 4. Using Docker (Recommended)

```bash
# Build and start all services
docker-compose up -d

# View logs
docker-compose logs -f

# Stop services
docker-compose down
```

## Project Structure

```
cursor-project/
├── backend/              # FastAPI backend
│   ├── src/
│   │   ├── products/    # Products module
│   │   ├── users/       # Users/Auth module
│   │   ├── orders/      # Orders module
│   │   └── shared/      # Shared utilities
│   ├── tests/           # Test suite
│   └── main.py          # Application entry point
├── frontend/            # React frontend
│   ├── src/
│   │   ├── features/    # Feature modules
│   │   ├── shared/     # Shared components
│   │   └── pages/      # Page components
│   └── package.json
└── docs/                # Documentation
```

## Environment Variables

### Backend

Create `.env` file in `backend/`:

```env
DATABASE_URL=ecommerce.db
JWT_SECRET_KEY=your-secret-key-here
ENVIRONMENT=development
LOG_LEVEL=INFO
CORS_ORIGINS=http://localhost:3000
```

### Frontend

Create `.env` file in `frontend/`:

```env
VITE_API_URL=http://localhost:8000
```

## Running Tests

### Backend Tests

```bash
cd backend
pytest tests/ -v
pytest tests/ --cov=src --cov-report=html
```

### Frontend Tests

```bash
cd frontend
pnpm test
```

## Accessing Documentation

- **API Docs**: http://localhost:8000/docs (Swagger UI)
- **ReDoc**: http://localhost:8000/redoc
- **Health Check**: http://localhost:8000/health
- **Metrics**: http://localhost:8000/metrics (Prometheus format)

## Common Issues

### Database Connection Errors

Ensure the database file exists or run:
```bash
cd backend
python -c "from src.shared.database import init_db; init_db()"
```

### Port Already in Use

Change ports in `docker-compose.yml` or update environment variables.

### Module Not Found Errors

Ensure virtual environment is activated and dependencies are installed:
```bash
pip install -r requirements.txt
```

