# Contributing Guidelines

## Code Style

### Backend (Python)

- Follow **PEP 8** style guide
- Use **type hints** for all function signatures
- Maximum line length: **100 characters**
- Use **Black** for formatting (configured in project)

```bash
# Format code
black src/

# Check formatting
black --check src/
```

### Frontend (TypeScript/React)

- Use **TypeScript** strict mode
- Follow **React best practices**
- Use **functional components** with hooks
- Maximum line length: **100 characters**

```bash
# Lint code
pnpm lint

# Format code
pnpm format
```

## Architecture Rules

### Backend Clean Architecture

- ✅ **Domain Layer**: No external dependencies
- ✅ **Application Layer**: Only depends on Domain
- ✅ **Infrastructure Layer**: Implements Domain interfaces
- ✅ **Use Dependency Injection**: No direct instantiation

### Frontend Feature-Based Architecture

- ✅ **Self-contained features**: Minimal dependencies between features
- ✅ **Shared components**: Only truly reusable components in `shared/`
- ✅ **TypeScript types**: Define types before implementation
- ✅ **Custom hooks**: Extract reusable logic

## Commit Messages

Follow **Conventional Commits**:

```
feat: add user registration endpoint
fix: resolve SQL injection vulnerability
docs: update API documentation
refactor: extract product service to shared
test: add unit tests for order repository
chore: update dependencies
```

## Pull Request Process

1. **Create feature branch** from `main`:
   ```bash
   git checkout -b feature/your-feature-name
   ```

2. **Make changes** following architecture rules

3. **Run tests** and ensure they pass:
   ```bash
   # Backend
   cd backend && pytest tests/ -v
   
   # Frontend
   cd frontend && pnpm test
   ```

4. **Check linting**:
   ```bash
   # Backend
   black --check src/
   flake8 src/
   
   # Frontend
   pnpm lint
   ```

5. **Update documentation** if needed

6. **Create Pull Request** with:
   - Clear description of changes
   - Reference to related issues
   - Screenshots (for UI changes)

## Testing Requirements

- **New features**: Must include unit tests
- **Bug fixes**: Must include regression tests
- **Coverage**: Maintain >70% code coverage

## Documentation Requirements

- **API endpoints**: Must be documented in OpenAPI/Swagger
- **Complex logic**: Must include docstrings/comments
- **Architecture changes**: Must update ADRs

## Code Review Checklist

- [ ] Code follows architecture rules
- [ ] Tests are included and passing
- [ ] Documentation is updated
- [ ] No security vulnerabilities
- [ ] Performance considerations addressed
- [ ] Error handling is proper

## Questions?

Open an issue or contact the maintainers.

