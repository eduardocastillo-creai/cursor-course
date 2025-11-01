import React from 'react'
import { useNavigate } from 'react-router-dom'
import { Card, Typography, Tag, Button, List, Empty } from 'antd'
import { EyeOutlined } from '@ant-design/icons'
import { ProtectedRoute } from '@features/Auth'
import { useOrders } from '../hooks/useOrders'
import { formatCurrency, formatDate } from '@shared/utils/formatters'
import LoadingSpinner from '@shared/components/LoadingSpinner'
import type { Order } from '../types/orders.types'

const { Title } = Typography

/**
 * Orders history page - displays user's order history
 * Protected route - requires authentication
 * 
 * @example
 * ```tsx
 * <Route
 *   path="/orders"
 *   element={
 *     <ProtectedRoute>
 *       <OrdersPage />
 *     </ProtectedRoute>
 *   }
 * />
 * ```
 */
const OrdersPage: React.FC = () => {
  const navigate = useNavigate()
  const { orders, loading, error } = useOrders({ immediate: true })

  const getStatusColor = (status: Order['status']) => {
    const colors: Record<Order['status'], string> = {
      pending: 'orange',
      confirmed: 'blue',
      processing: 'cyan',
      shipped: 'purple',
      delivered: 'green',
      cancelled: 'red',
    }
    return colors[status] || 'default'
  }

  if (loading) {
    return <LoadingSpinner fullScreen tip="Loading orders..." />
  }

  if (error) {
    return (
      <div style={{ padding: '2rem', textAlign: 'center' }}>
        <Title level={3}>Error loading orders</Title>
        <p>{error.message}</p>
      </div>
    )
  }

  if (orders.length === 0) {
    return (
      <div style={{ padding: '2rem', textAlign: 'center' }}>
        <Empty
          description="You haven't placed any orders yet"
          image={Empty.PRESENTED_IMAGE_SIMPLE}
        >
          <Button type="primary" onClick={() => navigate('/products')}>
            Start Shopping
          </Button>
        </Empty>
      </div>
    )
  }

  return (
    <div style={{ padding: '2rem', maxWidth: '1200px', margin: '0 auto' }}>
      <Title level={2} style={{ marginBottom: '2rem' }}>
        Order History
      </Title>

      <List
        dataSource={orders}
        renderItem={(order) => (
          <List.Item>
            <Card
              style={{ width: '100%' }}
              actions={[
                <Button
                  key="view"
                  icon={<EyeOutlined />}
                  onClick={() => navigate(`/orders/${order.id}`)}
                >
                  View Details
                </Button>,
              ]}
            >
              <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'start' }}>
                <div>
                  <Title level={4} style={{ margin: 0 }}>
                    Order #{order.id}
                  </Title>
                  <p style={{ margin: '0.5rem 0', color: '#666' }}>
                    {formatDate(order.createdAt || '')}
                  </p>
                  <p style={{ margin: '0.5rem 0' }}>
                    <strong>Items:</strong> {order.items.length} {order.items.length === 1 ? 'item' : 'items'}
                  </p>
                  <p style={{ margin: '0.5rem 0' }}>
                    <strong>Shipping to:</strong>{' '}
                    {order.shippingAddress.city}, {order.shippingAddress.state}
                  </p>
                </div>
                <div style={{ textAlign: 'right' }}>
                  <Tag color={getStatusColor(order.status)} style={{ fontSize: '0.875rem', padding: '0.25rem 0.75rem' }}>
                    {order.status.toUpperCase()}
                  </Tag>
                  <Title level={3} style={{ margin: '0.5rem 0 0 0', color: '#1890ff' }}>
                    {formatCurrency(order.totalAmount)}
                  </Title>
                </div>
              </div>
            </Card>
          </List.Item>
        )}
      />
    </div>
  )
}

// Wrap with ProtectedRoute
const ProtectedOrdersPage: React.FC = () => (
  <ProtectedRoute>
    <OrdersPage />
  </ProtectedRoute>
)

export default ProtectedOrdersPage

