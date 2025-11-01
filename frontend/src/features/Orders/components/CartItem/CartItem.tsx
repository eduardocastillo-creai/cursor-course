import React, { memo, useCallback } from 'react'
import { Card, Button, InputNumber, Image } from 'antd'
import { DeleteOutlined } from '@ant-design/icons'
import { formatCurrency } from '@shared/utils/formatters'
import { useCart } from '../../hooks/useCart'
import type { CartItem as CartItemType } from '../../types/orders.types'

interface CartItemProps {
  item: CartItemType
}

/**
 * Cart item component - displays a single cart item with quantity controls
 * Memoized for performance optimization
 * 
 * @example
 * ```tsx
 * <CartItem item={cartItem} />
 * ```
 */
const CartItem: React.FC<CartItemProps> = memo(({ item }) => {
  const { updateQuantity, removeItem } = useCart()

  const handleQuantityChange = useCallback(
    (value: number | null) => {
      if (value !== null && value > 0) {
        updateQuantity(item.product.id, value)
      }
    },
    [item.product.id, updateQuantity]
  )

  const handleRemove = useCallback(() => {
    removeItem(item.product.id)
  }, [item.product.id, removeItem])

  const itemTotal = item.product.price * item.quantity

  return (
    <Card
      style={{ marginBottom: '1rem' }}
      actions={[
        <Button
          key="remove"
          type="text"
          danger
          icon={<DeleteOutlined />}
          onClick={handleRemove}
          aria-label="Remove item"
        >
          Remove
        </Button>,
      ]}
    >
      <div style={{ display: 'flex', gap: '1rem' }}>
        {item.product.imageUrl ? (
          <Image
            src={item.product.imageUrl}
            alt={item.product.name}
            width={80}
            height={80}
            style={{ objectFit: 'cover', borderRadius: '4px' }}
            preview={false}
          />
        ) : (
          <div
            style={{
              width: 80,
              height: 80,
              display: 'flex',
              alignItems: 'center',
              justifyContent: 'center',
              background: '#f0f0f0',
              borderRadius: '4px',
              color: '#999',
              fontSize: '0.75rem',
            }}
          >
            No Image
          </div>
        )}

        <div style={{ flex: 1 }}>
          <h3 style={{ margin: 0, marginBottom: '0.5rem' }}>{item.product.name}</h3>
          <p style={{ margin: 0, color: '#666', fontSize: '0.875rem' }}>
            {formatCurrency(item.product.price)} each
          </p>
          
          <div style={{ display: 'flex', alignItems: 'center', gap: '1rem', marginTop: '0.75rem' }}>
            <div>
              <label style={{ marginRight: '0.5rem', fontSize: '0.875rem' }}>Quantity:</label>
              <InputNumber
                min={1}
                max={item.product.stock || 999}
                value={item.quantity}
                onChange={handleQuantityChange}
                size="small"
              />
            </div>
            
            <div style={{ marginLeft: 'auto', fontWeight: 'bold', fontSize: '1.1rem' }}>
              {formatCurrency(itemTotal)}
            </div>
          </div>
        </div>
      </div>
    </Card>
  )
})

CartItem.displayName = 'CartItem'

export default CartItem

