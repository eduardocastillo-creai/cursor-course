import React from 'react'
import { useNavigate } from 'react-router-dom'
import { Button, Typography, Empty } from 'antd'
import { ShoppingOutlined } from '@ant-design/icons'
import { useCart } from '../hooks/useCart'
import CartItem from '../components/CartItem/CartItem'
import CartSummary from '../components/CartSummary/CartSummary'
import LoadingSpinner from '@shared/components/LoadingSpinner'

const { Title } = Typography

/**
 * Cart page - displays shopping cart items and summary
 * 
 * @example
 * ```tsx
 * <Route path="/cart" element={<CartPage />} />
 * ```
 */
const CartPage: React.FC = () => {
  const navigate = useNavigate()
  const { items, loading, getTotalItems } = useCart()

  const handleCheckout = () => {
    navigate('/checkout')
  }

  if (loading) {
    return <LoadingSpinner fullScreen tip="Loading cart..." />
  }

  if (items.length === 0) {
    return (
      <div style={{ padding: '2rem', textAlign: 'center' }}>
        <Empty
          description="Your cart is empty"
          image={Empty.PRESENTED_IMAGE_SIMPLE}
        >
          <Button
            type="primary"
            icon={<ShoppingOutlined />}
            onClick={() => navigate('/products')}
          >
            Start Shopping
          </Button>
        </Empty>
      </div>
    )
  }

  return (
    <div style={{ padding: '2rem', maxWidth: '1200px', margin: '0 auto' }}>
      <Title level={2} style={{ marginBottom: '2rem' }}>
        Shopping Cart ({getTotalItems()} {getTotalItems() === 1 ? 'item' : 'items'})
      </Title>

      <div style={{ display: 'flex', gap: '2rem', flexWrap: 'wrap' }}>
        <div style={{ flex: '1 1 600px' }}>
          {items.map((item) => (
            <CartItem key={item.product.id} item={item} />
          ))}
        </div>

        <div style={{ flex: '0 0 350px' }}>
          <CartSummary />
          <Button
            type="primary"
            size="large"
            block
            onClick={handleCheckout}
            style={{ marginTop: '1rem' }}
          >
            Proceed to Checkout
          </Button>
        </div>
      </div>
    </div>
  )
}

export default CartPage

