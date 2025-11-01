"""
User Repository Implementation
Infrastructure layer - handles data persistence using parameterized queries
"""
from typing import Optional
import sqlite3
from ...domain.interfaces.repositories import IUserRepository
from ...domain.models.user import User
from ...domain.value_objects.email import Email
from ...domain.value_objects.password import Password
from datetime import datetime


class UserRepository(IUserRepository):
    """
    SQLite implementation of User Repository
    
    Uses parameterized queries to prevent SQL injection.
    Handles conversion between domain entities and database models.
    """
    
    def __init__(self, db_path: str = "ecommerce.db"):
        """
        Initialize User Repository
        
        Args:
            db_path: Path to SQLite database file
        """
        self._db_path = db_path
        self._ensure_table_exists()
    
    def _ensure_table_exists(self) -> None:
        """Ensure users table exists"""
        conn = self._get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute("""
                CREATE TABLE IF NOT EXISTS users (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    email TEXT UNIQUE NOT NULL,
                    password_hash TEXT NOT NULL,
                    first_name TEXT NOT NULL,
                    last_name TEXT NOT NULL,
                    role TEXT NOT NULL DEFAULT 'customer',
                    is_active INTEGER DEFAULT 1,
                    created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    updated_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
                    CHECK (role IN ('customer', 'admin'))
                )
            """)
            
            # Create index on email for faster lookups
            cursor.execute("""
                CREATE INDEX IF NOT EXISTS idx_users_email ON users(email)
            """)
            
            conn.commit()
        finally:
            conn.close()
    
    def _get_connection(self) -> sqlite3.Connection:
        """Get database connection"""
        conn = sqlite3.connect(self._db_path)
        conn.row_factory = sqlite3.Row  # Enable column access by name
        return conn
    
    async def create(self, user: User) -> User:
        """
        Create a new user in database
        
        Uses parameterized query to prevent SQL injection.
        """
        conn = self._get_connection()
        cursor = conn.cursor()
        
        try:
            # Use parameterized query (safe from SQL injection)
            cursor.execute("""
                INSERT INTO users (email, password_hash, first_name, last_name, role, is_active, created_at, updated_at)
                VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """, (
                user.email.value,
                user.password.hashed_value,
                user.first_name,
                user.last_name,
                user.role,
                1 if user.is_active else 0,
                user.created_at.isoformat(),
                user.updated_at.isoformat(),
            ))
            
            user_id = cursor.lastrowid
            conn.commit()
            
            # Return user with assigned ID
            return User(
                id=user_id,
                email=user.email,
                password=user.password,
                first_name=user.first_name,
                last_name=user.last_name,
                role=user.role,
                is_active=user.is_active,
                created_at=user.created_at,
                updated_at=user.updated_at,
            )
        except sqlite3.IntegrityError as e:
            conn.rollback()
            if "UNIQUE constraint failed" in str(e):
                raise ValueError(f"User with email {user.email.value} already exists")
            raise Exception(f"Error creating user: {str(e)}")
        except Exception as e:
            conn.rollback()
            raise Exception(f"Error creating user: {str(e)}")
        finally:
            conn.close()
    
    async def get_by_id(self, user_id: int) -> Optional[User]:
        """Get user by ID using parameterized query"""
        conn = self._get_connection()
        cursor = conn.cursor()
        
        try:
            # Use parameterized query (safe from SQL injection)
            cursor.execute("""
                SELECT id, email, password_hash, first_name, last_name, role, is_active, created_at, updated_at
                FROM users
                WHERE id = ?
            """, (user_id,))
            
            row = cursor.fetchone()
            if not row:
                return None
            
            return self._row_to_domain_entity(row)
        finally:
            conn.close()
    
    async def get_by_email(self, email: Email) -> Optional[User]:
        """Get user by email using parameterized query"""
        conn = self._get_connection()
        cursor = conn.cursor()
        
        try:
            # Use parameterized query (safe from SQL injection)
            cursor.execute("""
                SELECT id, email, password_hash, first_name, last_name, role, is_active, created_at, updated_at
                FROM users
                WHERE email = ?
            """, (email.value,))
            
            row = cursor.fetchone()
            if not row:
                return None
            
            return self._row_to_domain_entity(row)
        finally:
            conn.close()
    
    async def update(self, user: User) -> User:
        """Update existing user using parameterized query"""
        if user.id is None:
            raise ValueError("Cannot update user without ID")
        
        conn = self._get_connection()
        cursor = conn.cursor()
        
        try:
            # Use parameterized query (safe from SQL injection)
            cursor.execute("""
                UPDATE users
                SET email = ?, password_hash = ?, first_name = ?, last_name = ?,
                    role = ?, is_active = ?, updated_at = ?
                WHERE id = ?
            """, (
                user.email.value,
                user.password.hashed_value,
                user.first_name,
                user.last_name,
                user.role,
                1 if user.is_active else 0,
                datetime.utcnow().isoformat(),
                user.id,
            ))
            
            if cursor.rowcount == 0:
                raise LookupError(f"User with ID {user.id} not found")
            
            conn.commit()
            return user
        except LookupError:
            raise
        except Exception as e:
            conn.rollback()
            raise Exception(f"Error updating user: {str(e)}")
        finally:
            conn.close()
    
    async def exists(self, email: Email) -> bool:
        """Check if user exists using parameterized query"""
        conn = self._get_connection()
        cursor = conn.cursor()
        
        try:
            cursor.execute("SELECT 1 FROM users WHERE email = ?", (email.value,))
            return cursor.fetchone() is not None
        finally:
            conn.close()
    
    def _row_to_domain_entity(self, row: sqlite3.Row) -> User:
        """
        Convert database row to domain entity
        
        Args:
            row: Database row (sqlite3.Row)
            
        Returns:
            User domain entity
        """
        created_at = datetime.fromisoformat(row['created_at']) if row['created_at'] else None
        updated_at = datetime.fromisoformat(row['updated_at']) if row['updated_at'] else None
        
        return User(
            id=row['id'],
            email=Email(row['email']),
            password=Password(hashed_password=row['password_hash']),
            first_name=row['first_name'],
            last_name=row['last_name'],
            role=row['role'],
            is_active=bool(row['is_active']),
            created_at=created_at,
            updated_at=updated_at,
        )

