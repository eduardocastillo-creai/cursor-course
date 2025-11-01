import React, { memo, useCallback } from 'react'
import { Card, Button, Tag, Image } from 'antd'
import { ShoppingCartOutlined, HeartOutlined } from '@ant-design/icons'
import { formatCurrency } from '@shared/utils/formatters'
import type { Product } from '../../types/products.types'

const { Meta } = Card

interface ProductCardProps {
  product: Product
  onAddToCart?: (product: Product) => void
  onViewDetails?: (productId: number) => void
  onAddToWishlist?: (productId: number) => void
}

/**
 * Product card component - displays product information in a card format
 * Memoized for performance optimization
 * 
 * @example
 * ```tsx
 * <ProductCard
 *   product={product}
 *   onAddToCart={(product) => addToCart(product.id)}
 *   onViewDetails={(id) => navigate(`/products/${id}`)}
 * />
 * ```
 */
const ProductCard: React.FC<ProductCardProps> = memo(({
  product,
  onAddToCart,
  onViewDetails,
  onAddToWishlist,
}) => {
  const handleAddToCart = useCallback(() => {
    onAddToCart?.(product)
  }, [product, onAddToCart])

  const handleViewDetails = useCallback(() => {
    onViewDetails?.(product.id)
  }, [product.id, onViewDetails])

  const handleAddToWishlist = useCallback(() => {
    onAddToWishlist?.(product.id)
  }, [product.id, onAddToWishlist])

  const isOutOfStock = product.stock === 0

  return (
    <Card
      hoverable
      style={{ width: '100%' }}
      cover={
        product.imageUrl ? (
          <Image
            alt={product.name}
            src={product.imageUrl}
            height={200}
            style={{ objectFit: 'cover' }}
            preview={false}
          />
        ) : (
          <div
            style={{
              height: 200,
              display: 'flex',
              alignItems: 'center',
              justifyContent: 'center',
              background: '#f0f0f0',
              color: '#999',
            }}
          >
            No Image
          </div>
        )
      }
      actions={[
        <Button
          key="wishlist"
          type="text"
          icon={<HeartOutlined />}
          onClick={handleAddToWishlist}
          aria-label="Add to wishlist"
        />,
        <Button
          key="cart"
          type="primary"
          icon={<ShoppingCartOutlined />}
          onClick={handleAddToCart}
          disabled={isOutOfStock}
          aria-label="Add to cart"
        >
          {isOutOfStock ? 'Out of Stock' : 'Add to Cart'}
        </Button>,
      ]}
    >
      <Meta
        title={
          <div
            onClick={handleViewDetails}
            style={{ cursor: 'pointer' }}
            role="button"
            tabIndex={0}
            onKeyDown={(e) => {
              if (e.key === 'Enter' || e.key === ' ') {
                handleViewDetails()
              }
            }}
          >
            {product.name}
          </div>
        }
        description={
          <div>
            <div style={{ marginBottom: '0.5rem' }}>
              <Tag color="blue">{product.category}</Tag>
              {product.stock > 0 && (
                <Tag color="green">{product.stock} in stock</Tag>
              )}
              {isOutOfStock && <Tag color="red">Out of Stock</Tag>}
            </div>
            <div style={{ fontSize: '1.25rem', fontWeight: 'bold', color: '#1890ff' }}>
              {formatCurrency(product.price)}
            </div>
            {product.description && (
              <p
                style={{
                  marginTop: '0.5rem',
                  fontSize: '0.875rem',
                  color: '#666',
                  overflow: 'hidden',
                  textOverflow: 'ellipsis',
                  display: '-webkit-box',
                  WebkitLineClamp: 2,
                  WebkitBoxOrient: 'vertical',
                }}
              >
                {product.description}
              </p>
            )}
          </div>
        }
      />
    </Card>
  )
})

ProductCard.displayName = 'ProductCard'

export default ProductCard

