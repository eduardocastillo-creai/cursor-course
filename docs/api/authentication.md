# Authentication API Documentation

## Overview

The API uses **JWT (JSON Web Tokens)** for authentication. Tokens are passed in the `Authorization` header as Bearer tokens.

## Endpoints

### Register User

```http
POST /api/v1/auth/register
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "SecurePass123!",
  "first_name": "John",
  "last_name": "Doe"
}
```

**Response:**
```json
{
  "access_token": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "refresh_token": "eyJ0eXAiOiJKV1QiLCJhbGc...",
  "user": {
    "id": 1,
    "email": "user@example.com",
    "first_name": "John",
    "last_name": "Doe",
    "role": "customer",
    "is_active": true
  }
}
```

### Login

```http
POST /api/v1/auth/login
Content-Type: application/json

{
  "email": "user@example.com",
  "password": "SecurePass123!"
}
```

**Response:** Same as register endpoint

### Refresh Token

```http
POST /api/v1/auth/refresh
Content-Type: application/json

{
  "refresh_token": "eyJ0eXAiOiJKV1QiLCJhbGc..."
}
```

**Response:** New access and refresh tokens

### Get Current User

```http
GET /api/v1/auth/me
Authorization: Bearer {access_token}
```

**Response:**
```json
{
  "id": 1,
  "email": "user@example.com",
  "first_name": "John",
  "last_name": "Doe",
  "role": "customer",
  "is_active": true,
  "created_at": "2024-01-01T00:00:00",
  "updated_at": "2024-01-01T00:00:00"
}
```

## Using Authentication

### Frontend Example

```typescript
// Set token after login
apiClient.setAuthToken(response.access_token);

// Include token in requests
const products = await apiClient.get('/api/v1/products');

// Token is automatically added by apiClient interceptor
```

### cURL Example

```bash
# Login
TOKEN=$(curl -X POST http://localhost:8000/api/v1/auth/login \
  -H "Content-Type: application/json" \
  -d '{"email":"user@example.com","password":"SecurePass123!"}' \
  | jq -r '.access_token')

# Use token
curl -X GET http://localhost:8000/api/v1/products \
  -H "Authorization: Bearer $TOKEN"
```

## Token Expiration

- **Access Token**: 24 hours
- **Refresh Token**: 7 days

## Protected Endpoints

All endpoints except `/api/v1/auth/*` require authentication. Use the `Authorization: Bearer {token}` header.

## Admin Access

Admin-only endpoints require:
1. Valid authentication token
2. User role = "admin"

Admin endpoints are prefixed with `/api/v1/admin/`

