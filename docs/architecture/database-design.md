# Database Design

## Entity Relationship Diagram

```
┌─────────────┐         ┌─────────────┐         ┌─────────────┐
│    Users    │         │   Products  │         │   Orders    │
├─────────────┤         ├─────────────┤         ├─────────────┤
│ id (PK)     │         │ id (PK)     │         │ id (PK)     │
│ email       │         │ name        │         │ user_id (FK)│
│ password    │         │ price       │         │ subtotal    │
│ first_name  │         │ stock       │         │ tax_amount  │
│ last_name   │         │ category    │         │ total       │
│ role        │         │ description │         │ status      │
│ is_active   │         │ is_active   │         │ created_at  │
│ created_at  │         │ created_at  │         └─────────────┘
│ updated_at  │         │ updated_at  │               │
└─────────────┘         └─────────────┘               │
                                                       │
                                              ┌───────────────┐
                                              │  Order Items  │
                                              ├───────────────┤
                                              │ id (PK)       │
                                              │ order_id (FK) │
                                              │ product_id    │
                                              │ quantity      │
                                              │ unit_price    │
                                              │ product_name  │
                                              └───────────────┘
```

## Tables

### Users Table
- **Purpose**: Store user accounts and authentication data
- **Key Fields**: email (unique), password (hashed), role
- **Relationships**: One-to-many with Orders

### Products Table
- **Purpose**: Store product catalog
- **Key Fields**: name, price, stock, category
- **Relationships**: Referenced by Order Items

### Orders Table
- **Purpose**: Store customer orders
- **Key Fields**: user_id, total_amount, status, shipping_address
- **Relationships**: One-to-many with Order Items, many-to-one with Users

### Order Items Table
- **Purpose**: Store individual items in an order
- **Key Fields**: order_id, product_id, quantity, unit_price
- **Note**: Product snapshot (name, price) stored for historical accuracy

## Migration Strategy

Currently using SQLite for development. Production should use PostgreSQL with:
- Proper foreign key constraints
- Indexes on frequently queried fields
- Connection pooling
- Read replicas for scalability

