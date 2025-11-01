"""
Order Repository Implementation
Infrastructure layer - handles data persistence using parameterized queries
"""
from typing import List, Optional, Dict, Any
import sqlite3
from datetime import datetime
from ...domain.interfaces.repositories import IOrderRepository
from ...domain.models.order import Order, OrderItem, OrderStatus
from ...domain.value_objects.shipping_address import ShippingAddress
from ...products.domain.value_objects.price import Price


class OrderRepository(IOrderRepository):
    """
    SQLite implementation of Order Repository
    
    Uses parameterized queries to prevent SQL injection.
    Handles conversion between domain entities and database models.
    """
    
    def __init__(self, db_path: str = "ecommerce.db"):
        """
        Initialize Order Repository
        
        Args:
            db_path: Path to SQLite database file
        """
        self._db_path = db_path
        self._ensure_tables_exist()
    
    def _ensure_tables_exist(self) -> None:
        """Ensure orders and order_items tables exist"""
        conn = self._get_connection()
        cursor = conn.cursor()
        
        try:
            # Create orders table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS orders (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    user_id INTEGER NOT NULL,
                    subtotal REAL NOT NULL,
                    tax_amount REAL NOT NULL,
                    shipping_amount REAL NOT NULL,
                    total_amount REAL NOT NULL,
                    status TEXT NOT NULL DEFAULT 'pending',
                    street TEXT NOT NULL,
                    city TEXT NOT NULL,
                    state TEXT NOT NULL,
                    zip_code TEXT NOT NULL,
                    country TEXT NOT NULL DEFAULT 'United States',
                    payment_method TEXT NOT NULL,
                    tracking_number TEXT,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    CHECK (status IN ('pending', 'confirmed', 'processing', 'shipped', 'delivered', 'cancelled'))
                )
            """)
            
            # Create order_items table
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS order_items (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    order_id INTEGER NOT NULL,
                    product_id INTEGER NOT NULL,
                    product_name TEXT NOT NULL,
                    quantity INTEGER NOT NULL,
                    unit_price REAL NOT NULL,
                    product_image_url TEXT,
                    FOREIGN KEY (order_id) REFERENCES orders(id) ON DELETE CASCADE
                )
            """)
            
            # Create indexes
            cursor.execute("""
                CREATE INDEX IF NOT EXISTS idx_orders_user_id ON orders(user_id)
            """)
            cursor.execute("""
                CREATE INDEX IF NOT EXISTS idx_orders_status ON orders(status)
            """)
            cursor.execute("""
                CREATE INDEX IF NOT EXISTS idx_order_items_order_id ON order_items(order_id)
            """)
            
            conn.commit()
        finally:
            conn.close()
    
    def _get_connection(self) -> sqlite3.Connection:
        """Get database connection"""
        conn = sqlite3.connect(self._db_path)
        conn.row_factory = sqlite3.Row  # Enable column access by name
        return conn
    
    async def create(self, order: Order) -> Order:
        """
        Create a new order in database
        
        Uses parameterized queries to prevent SQL injection.
        """
        conn = self._get_connection()
        cursor = conn.cursor()
        
        try:
            # Insert order using parameterized query
            cursor.execute("""
                INSERT INTO orders (
                    user_id, subtotal, tax_amount, shipping_amount, total_amount,
                    status, street, city, state, zip_code, country,
                    payment_method, tracking_number, created_at, updated_at
                )
                VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                order.user_id,
                float(order.subtotal.decimal_value),
                float(order.tax_amount.decimal_value),
                float(order.shipping_amount.decimal_value),
                float(order.total_amount.decimal_value),
                order.status.value,
                order.shipping_address.street,
                order.shipping_address.city,
                order.shipping_address.state,
                order.shipping_address.zip_code,
                order.shipping_address.country,
                order.payment_method,
                order.tracking_number,
                order.created_at.isoformat(),
                order.updated_at.isoformat(),
            ))
            
            order_id = cursor.lastrowid
            
            # Insert order items using parameterized queries
            for item in order.items:
                cursor.execute("""
                    INSERT INTO order_items (
                        order_id, product_id, product_name, quantity, unit_price, product_image_url
                    )
                    VALUES (?, ?, ?, ?, ?, ?)
                """, (
                    order_id,
                    item.product_id,
                    item.product_name,
                    item.quantity,
                    float(item.unit_price.decimal_value),
                    item.product_image_url,
                ))
            
            conn.commit()
            
            # Return order with assigned ID
            return await self.get_by_id(order_id)
        except Exception as e:
            conn.rollback()
            raise Exception(f"Error creating order: {str(e)}")
        finally:
            conn.close()
    
    async def get_by_id(self, order_id: int) -> Optional[Order]:
        """Get order by ID using parameterized query"""
        conn = self._get_connection()
        cursor = conn.cursor()
        
        try:
            # Get order
            cursor.execute("""
                SELECT id, user_id, subtotal, tax_amount, shipping_amount, total_amount,
                       status, street, city, state, zip_code, country,
                       payment_method, tracking_number, created_at, updated_at
                FROM orders
                WHERE id = ?
            """, (order_id,))
            
            order_row = cursor.fetchone()
            if not order_row:
                return None
            
            # Get order items
            cursor.execute("""
                SELECT id, product_id, product_name, quantity, unit_price, product_image_url
                FROM order_items
                WHERE order_id = ?
            """, (order_id,))
            
            item_rows = cursor.fetchall()
            
            return self._rows_to_domain_entity(order_row, item_rows)
        finally:
            conn.close()
    
    async def get_by_user_id(self, user_id: int, filters: Optional[Dict[str, Any]] = None) -> List[Order]:
        """Get orders for a user with optional filters"""
        conn = self._get_connection()
        cursor = conn.cursor()
        
        try:
            query = """
                SELECT id, user_id, subtotal, tax_amount, shipping_amount, total_amount,
                       status, street, city, state, zip_code, country,
                       payment_method, tracking_number, created_at, updated_at
                FROM orders
                WHERE user_id = ?
            """
            params = [user_id]
            
            # Apply filters
            if filters:
                if 'status' in filters:
                    query += " AND status = ?"
                    params.append(filters['status'])
            
            query += " ORDER BY created_at DESC"
            
            cursor.execute(query, params)
            order_rows = cursor.fetchall()
            
            orders = []
            for order_row in order_rows:
                order_id = order_row['id']
                
                # Get order items
                cursor.execute("""
                    SELECT id, product_id, product_name, quantity, unit_price, product_image_url
                    FROM order_items
                    WHERE order_id = ?
                """, (order_id,))
                
                item_rows = cursor.fetchall()
                orders.append(self._rows_to_domain_entity(order_row, item_rows))
            
            return orders
        finally:
            conn.close()
    
    async def get_all(self, filters: Optional[Dict[str, Any]] = None) -> List[Order]:
        """Get all orders with optional filters"""
        conn = self._get_connection()
        cursor = conn.cursor()
        
        try:
            query = """
                SELECT id, user_id, subtotal, tax_amount, shipping_amount, total_amount,
                       status, street, city, state, zip_code, country,
                       payment_method, tracking_number, created_at, updated_at
                FROM orders
                WHERE 1=1
            """
            params = []
            
            # Apply filters
            if filters:
                if 'status' in filters:
                    query += " AND status = ?"
                    params.append(filters['status'])
                
                if 'user_id' in filters:
                    query += " AND user_id = ?"
                    params.append(filters['user_id'])
            
            query += " ORDER BY created_at DESC"
            
            cursor.execute(query, params)
            order_rows = cursor.fetchall()
            
            orders = []
            for order_row in order_rows:
                order_id = order_row['id']
                
                # Get order items
                cursor.execute("""
                    SELECT id, product_id, product_name, quantity, unit_price, product_image_url
                    FROM order_items
                    WHERE order_id = ?
                """, (order_id,))
                
                item_rows = cursor.fetchall()
                orders.append(self._rows_to_domain_entity(order_row, item_rows))
            
            return orders
        finally:
            conn.close()
    
    async def update(self, order: Order) -> Order:
        """Update existing order using parameterized query"""
        if order.id is None:
            raise ValueError("Cannot update order without ID")
        
        conn = self._get_connection()
        cursor = conn.cursor()
        
        try:
            # Update order using parameterized query
            cursor.execute("""
                UPDATE orders
                SET user_id = ?, subtotal = ?, tax_amount = ?, shipping_amount = ?, total_amount = ?,
                    status = ?, street = ?, city = ?, state = ?, zip_code = ?, country = ?,
                    payment_method = ?, tracking_number = ?, updated_at = ?
                WHERE id = ?
            """, (
                order.user_id,
                float(order.subtotal.decimal_value),
                float(order.tax_amount.decimal_value),
                float(order.shipping_amount.decimal_value),
                float(order.total_amount.decimal_value),
                order.status.value,
                order.shipping_address.street,
                order.shipping_address.city,
                order.shipping_address.state,
                order.shipping_address.zip_code,
                order.shipping_address.country,
                order.payment_method,
                order.tracking_number,
                datetime.utcnow().isoformat(),
                order.id,
            ))
            
            if cursor.rowcount == 0:
                raise LookupError(f"Order with ID {order.id} not found")
            
            conn.commit()
            return order
        except LookupError:
            raise
        except Exception as e:
            conn.rollback()
            raise Exception(f"Error updating order: {str(e)}")
        finally:
            conn.close()
    
    async def exists(self, order_id: int) -> bool:
        """Check if order exists using parameterized query"""
        conn = self._get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute("SELECT 1 FROM orders WHERE id = ?", (order_id,))
            return cursor.fetchone() is not None
        finally:
            conn.close()
    
    def _rows_to_domain_entity(self, order_row: sqlite3.Row, item_rows: List[sqlite3.Row]) -> Order:
        """
        Convert database rows to domain entity
        
        Args:
            order_row: Order database row
            item_rows: List of order item rows
            
        Returns:
            Order domain entity
        """
        # Parse timestamps
        created_at = datetime.fromisoformat(order_row['created_at']) if order_row['created_at'] else None
        updated_at = datetime.fromisoformat(order_row['updated_at']) if order_row['updated_at'] else None
        
        # Create shipping address
        shipping_address = ShippingAddress(
            street=order_row['street'],
            city=order_row['city'],
            state=order_row['state'],
            zip_code=order_row['zip_code'],
            country=order_row['country'],
        )
        
        # Create order items
        order_items = []
        for item_row in item_rows:
            order_item = OrderItem(
                id=item_row['id'],
                product_id=item_row['product_id'],
                product_name=item_row['product_name'],
                quantity=item_row['quantity'],
                unit_price=Price(float(item_row['unit_price'])),
                product_image_url=item_row['product_image_url'],
            )
            order_items.append(order_item)
        
        # Create order
        order = Order(
            id=order_row['id'],
            user_id=order_row['user_id'],
            items=order_items,
            shipping_address=shipping_address,
            payment_method=order_row['payment_method'],
            status=OrderStatus(order_row['status']),
            tracking_number=order_row['tracking_number'],
            created_at=created_at,
            updated_at=updated_at,
        )
        
        return order

