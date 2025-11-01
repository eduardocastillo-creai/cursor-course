# API Documentation

## Base URL

- **Development**: `http://localhost:8000`
- **Production**: `https://api.yourdomain.com`

## Authentication

All endpoints (except auth endpoints) require JWT authentication.

See [Authentication Guide](./authentication.md) for details.

## Interactive Documentation

- **Swagger UI**: `/docs` - Interactive API explorer
- **ReDoc**: `/redoc` - Alternative API documentation

## Endpoints Overview

### Authentication (`/api/v1/auth`)
- `POST /register` - Register new user
- `POST /login` - User login
- `POST /refresh` - Refresh access token
- `GET /me` - Get current user profile

### Products (`/api/v1/products`)
- `GET /` - List products (with filters)
- `GET /{id}` - Get product by ID
- `POST /` - Create product (Admin only)
- `PUT /{id}` - Update product (Admin only)
- `DELETE /{id}` - Delete product (Admin only)

### Orders (`/api/v1/orders`)
- `POST /` - Create order (Authenticated)
- `GET /` - List orders (user's orders or all if admin)
- `GET /{id}` - Get order by ID
- `PATCH /{id}/status` - Update order status (Admin only)

### Admin Endpoints (`/api/v1/admin/*`)
- Products management
- Users management
- Orders management
- All require admin role

## Response Format

### Success Response

```json
{
  "id": 1,
  "name": "Product Name",
  ...
}
```

### Error Response

```json
{
  "detail": "Error message here"
}
```

## Status Codes

- `200` - Success
- `201` - Created
- `204` - No Content
- `400` - Bad Request
- `401` - Unauthorized
- `403` - Forbidden
- `404` - Not Found
- `500` - Internal Server Error

## Rate Limiting

Currently no rate limiting. Will be implemented in Module 12 (Security).

## Versioning

API version is included in the path: `/api/v1/*`

Future versions will use `/api/v2/*`, etc.

