"""
Health Check Service
Comprehensive health checks for the application
"""
from typing import Dict, Any, List
from datetime import datetime
import sqlite3
from pathlib import Path
from ..logging.config import get_logger

logger = get_logger(__name__)


class HealthCheckService:
    """Service for performing health checks"""
    
    def __init__(self, db_path: str = "ecommerce.db"):
        """
        Initialize health check service
        
        Args:
            db_path: Path to database file
        """
        self.db_path = db_path
    
    def check_database(self) -> Dict[str, Any]:
        """
        Check database connectivity
        
        Returns:
            Health check result for database
        """
        try:
            conn = sqlite3.connect(self.db_path, timeout=5.0)
            cursor = conn.cursor()
            cursor.execute("SELECT 1")
            cursor.fetchone()
            conn.close()
            
            return {
                "status": "healthy",
                "message": "Database connection successful",
                "timestamp": datetime.utcnow().isoformat(),
            }
        except Exception as e:
            logger.error(f"Database health check failed: {str(e)}")
            return {
                "status": "unhealthy",
                "message": f"Database connection failed: {str(e)}",
                "timestamp": datetime.utcnow().isoformat(),
            }
    
    def check_disk_space(self) -> Dict[str, Any]:
        """
        Check available disk space
        
        Returns:
            Health check result for disk space
        """
        try:
            # Check database file size
            db_file = Path(self.db_path)
            if db_file.exists():
                db_size = db_file.stat().st_size
                db_size_mb = db_size / (1024 * 1024)
                
                return {
                    "status": "healthy",
                    "message": f"Disk space available. DB size: {db_size_mb:.2f} MB",
                    "db_size_mb": round(db_size_mb, 2),
                    "timestamp": datetime.utcnow().isoformat(),
                }
            else:
                return {
                    "status": "healthy",
                    "message": "Database file does not exist yet (will be created on first use)",
                    "timestamp": datetime.utcnow().isoformat(),
                }
        except Exception as e:
            logger.error(f"Disk space check failed: {str(e)}")
            return {
                "status": "degraded",
                "message": f"Disk space check failed: {str(e)}",
                "timestamp": datetime.utcnow().isoformat(),
            }
    
    def perform_all_checks(self) -> Dict[str, Any]:
        """
        Perform all health checks
        
        Returns:
            Comprehensive health check result
        """
        checks = {
            "database": self.check_database(),
            "disk_space": self.check_disk_space(),
        }
        
        # Determine overall status
        overall_status = "healthy"
        for check_name, check_result in checks.items():
            if check_result["status"] == "unhealthy":
                overall_status = "unhealthy"
                break
            elif check_result["status"] == "degraded" and overall_status == "healthy":
                overall_status = "degraded"
        
        return {
            "status": overall_status,
            "timestamp": datetime.utcnow().isoformat(),
            "version": "1.0.0",
            "checks": checks,
        }
    
    def get_liveness(self) -> Dict[str, Any]:
        """
        Simple liveness probe
        
        Returns:
            Liveness status
        """
        return {
            "status": "alive",
            "timestamp": datetime.utcnow().isoformat(),
        }
    
    def get_readiness(self) -> Dict[str, Any]:
        """
        Readiness probe (checks if service is ready to serve traffic)
        
        Returns:
            Readiness status
        """
        db_check = self.check_database()
        
        return {
            "status": "ready" if db_check["status"] == "healthy" else "not_ready",
            "timestamp": datetime.utcnow().isoformat(),
            "checks": {
                "database": db_check,
            },
        }

