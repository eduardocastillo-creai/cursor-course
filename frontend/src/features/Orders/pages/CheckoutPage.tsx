import React, { useCallback, useState } from 'react'
import { useNavigate } from 'react-router-dom'
import { Typography, message } from 'antd'
import { ProtectedRoute } from '@features/Auth'
import { useCart } from '../hooks/useCart'
import { ordersService } from '../services/ordersService'
import CartSummary from '../components/CartSummary/CartSummary'
import CheckoutForm from '../components/CheckoutForm/CheckoutForm'

const { Title } = Typography

/**
 * Checkout page - handles order creation
 * Protected route - requires authentication
 * 
 * @example
 * ```tsx
 * <Route
 *   path="/checkout"
 *   element={
 *     <ProtectedRoute>
 *       <CheckoutPage />
 *     </ProtectedRoute>
 *   }
 * />
 * ```
 */
const CheckoutPage: React.FC = () => {
  const navigate = useNavigate()
  const { items, clearCart, getTotalPrice } = useCart()
  const [loading, setLoading] = useState(false)

  const handleSubmit = useCallback(
    async (data: { shippingAddress: any; paymentMethod: string }) => {
      if (items.length === 0) {
        message.warning('Your cart is empty')
        return
      }

      setLoading(true)
      try {
        const orderData = {
          items: items.map((item) => ({
            productId: item.product.id,
            quantity: item.quantity,
          })),
          shippingAddress: data.shippingAddress,
          paymentMethod: data.paymentMethod,
        }

        const order = await ordersService.create(orderData)
        clearCart()
        message.success('Order placed successfully!')
        navigate(`/orders/${order.id}`)
      } catch (error: any) {
        message.error(error?.message || 'Failed to place order. Please try again.')
        console.error('Checkout error:', error)
      } finally {
        setLoading(false)
      }
    },
    [items, clearCart, navigate]
  )

  if (items.length === 0) {
    return (
      <div style={{ padding: '2rem', textAlign: 'center' }}>
        <Title level={3}>Your cart is empty</Title>
        <p>Please add items to your cart before checkout.</p>
      </div>
    )
  }

  return (
    <div style={{ padding: '2rem', maxWidth: '1200px', margin: '0 auto' }}>
      <Title level={2} style={{ marginBottom: '2rem' }}>
        Checkout
      </Title>

      <div style={{ display: 'flex', gap: '2rem', flexWrap: 'wrap' }}>
        <div style={{ flex: '1 1 600px' }}>
          <CheckoutForm onSubmit={handleSubmit} loading={loading} />
        </div>

        <div style={{ flex: '0 0 350px' }}>
          <CartSummary />
        </div>
      </div>
    </div>
  )
}

// Wrap with ProtectedRoute
const ProtectedCheckoutPage: React.FC = () => (
  <ProtectedRoute>
    <CheckoutPage />
  </ProtectedRoute>
)

export default ProtectedCheckoutPage

