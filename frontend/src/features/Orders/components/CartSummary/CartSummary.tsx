import React, { memo } from 'react'
import { Card, Typography, Divider } from 'antd'
import { formatCurrency } from '@shared/utils/formatters'
import { useCart } from '../../hooks/useCart'

const { Title, Text } = Typography

interface CartSummaryProps {
  subtotal?: number
  taxRate?: number
  shippingCost?: number
}

/**
 * Cart summary component - displays cart totals
 * Memoized for performance optimization
 * 
 * @example
 * ```tsx
 * <CartSummary
 *   subtotal={100}
 *   taxRate={0.1}
 *   shippingCost={10}
 * />
 * ```
 */
const CartSummary: React.FC<CartSummaryProps> = memo(({
  subtotal: providedSubtotal,
  taxRate = 0.1,
  shippingCost: providedShippingCost = 10,
}) => {
  const { getTotalPrice } = useCart()
  const subtotal = providedSubtotal ?? getTotalPrice()
  const taxAmount = subtotal * taxRate
  const shippingCost = subtotal > 100 ? 0 : providedShippingCost // Free shipping over $100
  const total = subtotal + taxAmount + shippingCost

  return (
    <Card>
      <Title level={4}>Order Summary</Title>
      
      <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '0.5rem' }}>
        <Text>Subtotal:</Text>
        <Text>{formatCurrency(subtotal)}</Text>
      </div>

      <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '0.5rem' }}>
        <Text>Tax ({taxRate * 100}%):</Text>
        <Text>{formatCurrency(taxAmount)}</Text>
      </div>

      <div style={{ display: 'flex', justifyContent: 'space-between', marginBottom: '0.5rem' }}>
        <Text>Shipping:</Text>
        <Text>
          {shippingCost === 0 ? (
            <Text type="success">FREE</Text>
          ) : (
            formatCurrency(shippingCost)
          )}
        </Text>
      </div>

      <Divider />

      <div style={{ display: 'flex', justifyContent: 'space-between' }}>
        <Title level={5} style={{ margin: 0 }}>Total:</Title>
        <Title level={4} style={{ margin: 0, color: '#1890ff' }}>
          {formatCurrency(total)}
        </Title>
      </div>

      {subtotal > 100 && (
        <Text type="success" style={{ fontSize: '0.875rem', display: 'block', marginTop: '0.5rem' }}>
          🎉 Free shipping on orders over $100!
        </Text>
      )}
    </Card>
  )
})

CartSummary.displayName = 'CartSummary'

export default CartSummary

