"""
Product Repository Implementation
Infrastructure layer - handles data persistence using parameterized queries
"""
from typing import List, Optional, Dict, Any
import sqlite3
from ...domain.interfaces.repositories import IProductRepository
from ...domain.models.product import Product
from ...domain.value_objects.price import Price
from ...domain.value_objects.stock import Stock
from datetime import datetime


class ProductRepository(IProductRepository):
    """
    SQLite implementation of Product Repository
    
    Uses parameterized queries to prevent SQL injection.
    Handles conversion between domain entities and database models.
    """
    
    def __init__(self, db_path: str = "ecommerce.db"):
        """
        Initialize Product Repository
        
        Args:
            db_path: Path to SQLite database file
        """
        self._db_path = db_path
    
    def _get_connection(self) -> sqlite3.Connection:
        """Get database connection"""
        conn = sqlite3.connect(self._db_path)
        conn.row_factory = sqlite3.Row  # Enable column access by name
        return conn
    
    async def create(self, product: Product) -> Product:
        """
        Create a new product in database
        
        Uses parameterized query to prevent SQL injection.
        """
        conn = self._get_connection()
        cursor = conn.cursor()
        
        try:
            # Use parameterized query (safe from SQL injection)
            cursor.execute("""
                INSERT INTO products (name, price, stock, category, description, is_active, created_at, updated_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                product.name,
                product.price.decimal_value,  # Use Decimal for precision
                product.stock.available,
                product.category,
                product.description,
                1 if product.is_active else 0,
                product.created_at.isoformat(),
                product.updated_at.isoformat(),
            ))
            
            product_id = cursor.lastrowid
            conn.commit()
            
            # Return product with assigned ID
            return Product(
                id=product_id,
                name=product.name,
                price=product.price,
                stock=product.stock,
                category=product.category,
                description=product.description,
                is_active=product.is_active,
                created_at=product.created_at,
                updated_at=product.updated_at,
            )
        except Exception as e:
            conn.rollback()
            raise Exception(f"Error creating product: {str(e)}")
        finally:
            conn.close()
    
    async def get_by_id(self, product_id: int) -> Optional[Product]:
        """Get product by ID using parameterized query"""
        conn = self._get_connection()
        cursor = conn.cursor()
        
        try:
            # Use parameterized query (safe from SQL injection)
            cursor.execute("""
                SELECT id, name, price, stock, category, description, is_active, created_at, updated_at
                FROM products
                WHERE id = ?
            """, (product_id,))
            
            row = cursor.fetchone()
            if not row:
                return None
            
            return self._row_to_domain_entity(row)
        finally:
            conn.close()
    
    async def get_all(self, filters: Optional[Dict[str, Any]] = None) -> List[Product]:
        """Get all products with optional filters using parameterized queries"""
        conn = self._get_connection()
        cursor = conn.cursor()
        
        try:
            # Build query with parameterized placeholders (safe from SQL injection)
            query = "SELECT id, name, price, stock, category, description, is_active, created_at, updated_at FROM products WHERE 1=1"
            params = []
            
            # Apply filters with parameterized queries
            if filters:
                if 'is_active' in filters:
                    query += " AND is_active = ?"
                    params.append(1 if filters['is_active'] else 0)
                elif 'is_active' not in filters:
                    # Default: only active products
                    query += " AND is_active = 1"
                
                if 'category' in filters:
                    query += " AND category = ?"
                    params.append(filters['category'])
                
                if 'min_price' in filters:
                    query += " AND price >= ?"
                    params.append(float(filters['min_price']))
                
                if 'max_price' in filters:
                    query += " AND price <= ?"
                    params.append(float(filters['max_price']))
                
                if 'search' in filters:
                    query += " AND name LIKE ?"
                    params.append(f"%{filters['search']}%")  # LIKE with parameterized query
            else:
                # Default: only active products
                query += " AND is_active = 1"
            
            cursor.execute(query, params)
            rows = cursor.fetchall()
            
            return [self._row_to_domain_entity(row) for row in rows]
        finally:
            conn.close()
    
    async def update(self, product: Product) -> Product:
        """Update existing product using parameterized query"""
        if product.id is None:
            raise ValueError("Cannot update product without ID")
        
        conn = self._get_connection()
        cursor = conn.cursor()
        
        try:
            # Use parameterized query (safe from SQL injection)
            cursor.execute("""
                UPDATE products
                SET name = ?, price = ?, stock = ?, category = ?, description = ?,
                    is_active = ?, updated_at = ?
                WHERE id = ?
            """, (
                product.name,
                product.price.decimal_value,
                product.stock.available,
                product.category,
                product.description,
                1 if product.is_active else 0,
                datetime.utcnow().isoformat(),
                product.id,
            ))
            
            if cursor.rowcount == 0:
                raise LookupError(f"Product with ID {product.id} not found")
            
            conn.commit()
            return product
        except LookupError:
            raise
        except Exception as e:
            conn.rollback()
            raise Exception(f"Error updating product: {str(e)}")
        finally:
            conn.close()
    
    async def delete(self, product_id: int) -> bool:
        """
        Soft delete product (set is_active = False)
        Uses parameterized query to prevent SQL injection.
        """
        conn = self._get_connection()
        cursor = conn.cursor()
        
        try:
            # Soft delete using parameterized query
            cursor.execute("""
                UPDATE products
                SET is_active = 0, updated_at = ?
                WHERE id = ?
            """, (datetime.utcnow().isoformat(), product_id))
            
            conn.commit()
            return cursor.rowcount > 0
        except Exception as e:
            conn.rollback()
            raise Exception(f"Error deleting product: {str(e)}")
        finally:
            conn.close()
    
    async def exists(self, product_id: int) -> bool:
        """Check if product exists using parameterized query"""
        conn = self._get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute("SELECT 1 FROM products WHERE id = ?", (product_id,))
            return cursor.fetchone() is not None
        finally:
            conn.close()
    
    def _row_to_domain_entity(self, row: sqlite3.Row) -> Product:
        """
        Convert database row to domain entity
        
        Args:
            row: Database row (sqlite3.Row)
            
        Returns:
            Product domain entity
        """
        created_at = datetime.fromisoformat(row['created_at']) if row['created_at'] else None
        updated_at = datetime.fromisoformat(row['updated_at']) if row['updated_at'] else None
        
        return Product(
            id=row['id'],
            name=row['name'],
            price=Price(float(row['price'])),
            stock=Stock(int(row['stock'])),
            category=row['category'],
            description=row['description'],
            is_active=bool(row['is_active']),
            created_at=created_at,
            updated_at=updated_at,
        )

