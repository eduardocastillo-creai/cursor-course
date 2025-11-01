"""
Prometheus Metrics
Application metrics for monitoring
"""
from prometheus_client import Counter, Histogram, Gauge, generate_latest, CONTENT_TYPE_LATEST
from fastapi import Response
from typing import Dict, Any
import time


# HTTP Metrics
http_requests_total = Counter(
    'http_requests_total',
    'Total number of HTTP requests',
    ['method', 'endpoint', 'status_code']
)

http_request_duration_seconds = Histogram(
    'http_request_duration_seconds',
    'HTTP request duration in seconds',
    ['method', 'endpoint'],
    buckets=(0.001, 0.005, 0.01, 0.025, 0.05, 0.1, 0.25, 0.5, 1.0, 2.5, 5.0, 10.0)
)

# Business Metrics
orders_created_total = Counter(
    'orders_created_total',
    'Total number of orders created'
)

products_viewed_total = Counter(
    'products_viewed_total',
    'Total number of products viewed',
    ['product_id']
)

users_registered_total = Counter(
    'users_registered_total',
    'Total number of users registered'
)

# System Metrics
active_connections = Gauge(
    'active_connections',
    'Number of active connections'
)

database_operations_total = Counter(
    'database_operations_total',
    'Total number of database operations',
    ['operation', 'table']
)

database_operation_duration_seconds = Histogram(
    'database_operation_duration_seconds',
    'Database operation duration in seconds',
    ['operation', 'table'],
    buckets=(0.001, 0.005, 0.01, 0.025, 0.05, 0.1, 0.25, 0.5, 1.0, 2.5, 5.0)
)


class MetricsCollector:
    """Helper class for collecting metrics"""
    
    @staticmethod
    def record_http_request(method: str, endpoint: str, status_code: int, duration: float):
        """Record HTTP request metrics"""
        http_requests_total.labels(
            method=method,
            endpoint=endpoint,
            status_code=status_code
        ).inc()
        
        http_request_duration_seconds.labels(
            method=method,
            endpoint=endpoint
        ).observe(duration)
    
    @staticmethod
    def record_order_created():
        """Record order creation"""
        orders_created_total.inc()
    
    @staticmethod
    def record_product_viewed(product_id: int):
        """Record product view"""
        products_viewed_total.labels(product_id=str(product_id)).inc()
    
    @staticmethod
    def record_user_registered():
        """Record user registration"""
        users_registered_total.inc()
    
    @staticmethod
    def record_database_operation(operation: str, table: str, duration: float):
        """Record database operation"""
        database_operations_total.labels(
            operation=operation,
            table=table
        ).inc()
        
        database_operation_duration_seconds.labels(
            operation=operation,
            table=table
        ).observe(duration)
    
    @staticmethod
    def set_active_connections(count: int):
        """Set active connections count"""
        active_connections.set(count)


def get_metrics_response() -> Response:
    """Get Prometheus metrics as HTTP response"""
    return Response(
        content=generate_latest(),
        media_type=CONTENT_TYPE_LATEST
    )

