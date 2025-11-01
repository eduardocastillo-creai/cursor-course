# Architecture Overview

## System Architecture

The e-commerce application follows **Clean Architecture** and **Domain-Driven Design (DDD)** principles with clear separation of concerns.

```
┌─────────────────────────────────────────────────────────────┐
│                      Frontend (React)                       │
│  ┌──────────────┐  ┌──────────────┐  ┌──────────────┐     │
│  │  Products    │  │     Auth     │  │    Orders    │     │
│  │   Feature    │  │   Feature    │  │   Feature    │     │
│  └──────────────┘  └──────────────┘  └──────────────┘     │
│                                                             │
│  ┌───────────────────────────────────────────────────┐   │
│  │         Shared (Components, Hooks, Utils)         │   │
│  └───────────────────────────────────────────────────┘   │
└─────────────────────┬───────────────────────────────────┘
                      │ HTTP/REST
┌─────────────────────▼───────────────────────────────────┐
│                  Backend (FastAPI)                       │
│  ┌───────────────────────────────────────────────────┐   │
│  │           Infrastructure Layer                    │   │
│  │  - API Endpoints (REST)                          │   │
│  │  - Database Repositories                         │   │
│  │  - External Services                             │   │
│  └───────────────────────────────────────────────────┘   │
│  ┌───────────────────────────────────────────────────┐   │
│  │          Application Layer                        │   │
│  │  - Use Cases (Business Logic)                    │   │
│  │  - Orchestration                                 │   │
│  └───────────────────────────────────────────────────┘   │
│  ┌───────────────────────────────────────────────────┐   │
│  │            Domain Layer                           │   │
│  │  - Entities (Business Models)                     │   │
│  │  - Value Objects                                  │   │
│  │  - Repository Interfaces                         │   │
│  └───────────────────────────────────────────────────┘   │
└─────────────────────┬───────────────────────────────────┘
                      │
┌─────────────────────▼───────────────────────────────────┐
│                  Database (SQLite/PostgreSQL)           │
└─────────────────────────────────────────────────────────┘
```

## Module Structure

### Backend Modules

Each module follows the same Clean Architecture structure:

```
{module}/
├── domain/                      # Core business logic (no dependencies)
│   ├── interfaces/              # Repository interfaces
│   ├── models/                  # Domain entities
│   └── value_objects/           # Immutable value objects
├── application/                 # Use cases
│   ├── create_{entity}.py
│   ├── get_{entity}.py
│   ├── update_{entity}.py
│   └── delete_{entity}.py
├── infrastructure/              # External concerns
│   ├── api/                     # FastAPI routes
│   └── db/repositories/         # Repository implementations
└── executions.py                # Dependency Injection
```

### Frontend Features

Each feature is self-contained:

```
{feature}/
├── components/                  # Feature-specific components
├── pages/                       # Feature pages
├── hooks/                       # Custom hooks
├── services/                    # API services
├── store/                       # Context API (if needed)
└── types/                       # TypeScript types
```

## Key Architectural Decisions

1. **Clean Architecture**: Separation of concerns with dependency inversion
2. **DDD**: Rich domain models with business logic
3. **Feature-Based Frontend**: Self-contained features for scalability
4. **Repository Pattern**: Abstraction of data access
5. **Dependency Injection**: Loose coupling and testability

For more details, see [Architecture Decision Records](./adr/README.md).

