# Common Issues and Solutions

## Backend Issues

### Database Connection Errors

**Problem**: `sqlite3.OperationalError: unable to open database file`

**Solution**:
```bash
cd backend
# Ensure database directory exists
mkdir -p data
# Initialize database
python -c "from src.shared.database import init_db; init_db()"
```

### Import Errors

**Problem**: `ModuleNotFoundError: No module named 'src'`

**Solution**: Ensure you're running from the backend directory:
```bash
cd backend
python main.py
```

Or set PYTHONPATH:
```bash
export PYTHONPATH="${PYTHONPATH}:$(pwd)"
```

### Port Already in Use

**Problem**: `Address already in use`

**Solution**: 
1. Find process using port 8000:
   ```bash
   lsof -i :8000  # macOS/Linux
   netstat -ano | findstr :8000  # Windows
   ```

2. Kill the process or change port:
   ```bash
   export PORT=8001
   python main.py
   ```

## Frontend Issues

### Module Not Found

**Problem**: `Cannot find module '@features/Products'`

**Solution**: Check `tsconfig.json` path aliases and ensure dependencies are installed:
```bash
cd frontend
pnpm install
```

### API Connection Errors

**Problem**: `NetworkError when attempting to fetch resource`

**Solution**:
1. Check backend is running: `http://localhost:8000/health`
2. Verify `VITE_API_URL` in `.env` file
3. Check CORS configuration in backend

### Build Errors

**Problem**: TypeScript errors during build

**Solution**:
```bash
# Check for type errors
pnpm exec tsc --noEmit

# Fix auto-fixable issues
pnpm lint --fix
```

## Docker Issues

### Container Won't Start

**Problem**: Container exits immediately

**Solution**: Check logs:
```bash
docker-compose logs backend
docker-compose logs frontend
```

### Volume Permission Errors

**Problem**: Permission denied on volumes

**Solution**: Fix permissions or use named volumes:
```bash
sudo chown -R $USER:$USER backend/data
```

## Testing Issues

### Tests Failing

**Problem**: Tests pass locally but fail in CI

**Solution**:
1. Ensure database is initialized in test setup
2. Check environment variables in CI configuration
3. Verify test isolation (no shared state)

### Coverage Reports Not Generating

**Problem**: Coverage HTML not created

**Solution**:
```bash
cd backend
pytest tests/ --cov=src --cov-report=html
# Reports will be in htmlcov/
```

## Performance Issues

### Slow API Responses

**Problem**: API requests are slow

**Solution**:
1. Check database queries (use indexes)
2. Enable connection pooling
3. Check metrics at `/metrics` endpoint
4. Review logs for slow queries

### Frontend Build is Large

**Problem**: Bundle size too large

**Solution**:
1. Use code splitting
2. Check for duplicate dependencies
3. Analyze bundle: `pnpm build --analyze`

## Still Having Issues?

1. Check [GitHub Issues](https://github.com/your-repo/issues)
2. Review [Architecture Documentation](../architecture/overview.md)
3. Contact maintainers

