# Testing Documentation

## Test Structure

```
tests/
├── conftest.py              # Shared fixtures
├── domain/                  # Domain layer tests
│   ├── test_value_objects.py
│   └── test_product_entity.py
├── application/             # Application layer tests
│   └── test_create_product.py
├── infrastructure/          # Infrastructure layer tests
│   └── test_product_repository.py
└── api/                     # API integration tests
    └── test_products_api.py
```

## Running Tests

### Run all tests
```bash
pytest
```

### Run with coverage
```bash
pytest --cov=src --cov-report=html
```

### Run specific test file
```bash
pytest tests/domain/test_value_objects.py
```

### Run by marker
```bash
pytest -m unit          # Unit tests only
pytest -m integration   # Integration tests only
pytest -m e2e          # End-to-end tests only
pytest -m domain       # Domain layer tests
```

### Run with verbose output
```bash
pytest -v
```

### Run and stop at first failure
```bash
pytest -x
```

## Test Coverage

Coverage reports are generated in:
- HTML: `htmlcov/index.html`
- XML: `coverage.xml`
- Terminal: displayed after test run

Target coverage: **70% minimum**

## Test Markers

- `@pytest.mark.unit` - Unit tests
- `@pytest.mark.integration` - Integration tests
- `@pytest.mark.e2e` - End-to-end tests
- `@pytest.mark.domain` - Domain layer tests
- `@pytest.mark.application` - Application layer tests
- `@pytest.mark.infrastructure` - Infrastructure layer tests
- `@pytest.mark.slow` - Slow running tests

## Writing Tests

### Unit Test Example
```python
@pytest.mark.unit
def test_price_creation():
    price = Price(99.99)
    assert price.value == 99.99
```

### Integration Test Example
```python
@pytest.mark.integration
@pytest.mark.asyncio
async def test_create_product_in_db(temp_db):
    repo = ProductRepository(db_path=temp_db)
    product = Product(...)
    created = await repo.create(product)
    assert created.id is not None
```

### Mock Example
```python
@pytest.mark.application
@pytest.mark.asyncio
async def test_create_product_use_case(mock_repository):
    use_case = CreateProduct(product_repository=mock_repository)
    result = await use_case.execute(...)
    mock_repository.create.assert_called_once()
```

