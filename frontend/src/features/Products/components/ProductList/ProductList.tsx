import React, { memo, useMemo, useCallback } from 'react'
import { Row, Col, Empty } from 'antd'
import ProductCard from '../ProductCard/ProductCard'
import LoadingSpinner from '@shared/components/LoadingSpinner'
import type { Product } from '../../types/products.types'

interface ProductListProps {
  products: Product[]
  loading?: boolean
  onAddToCart?: (product: Product) => void
  onViewDetails?: (productId: number) => void
  onAddToWishlist?: (productId: number) => void
  columns?: number
}

/**
 * Product list component with grid layout
 * Memoized for performance optimization
 * 
 * @example
 * ```tsx
 * <ProductList
 *   products={products}
 *   loading={loading}
 *   onAddToCart={handleAddToCart}
 *   onViewDetails={(id) => navigate(`/products/${id}`)}
 *   columns={4}
 * />
 * ```
 */
const ProductList: React.FC<ProductListProps> = memo(({
  products,
  loading = false,
  onAddToCart,
  onViewDetails,
  onAddToWishlist,
  columns = 4,
}) => {
  const span = useMemo(() => Math.floor(24 / columns), [columns])

  const handleAddToCart = useCallback(
    (product: Product) => {
      onAddToCart?.(product)
    },
    [onAddToCart]
  )

  const handleViewDetails = useCallback(
    (productId: number) => {
      onViewDetails?.(productId)
    },
    [onViewDetails]
  )

  const handleAddToWishlist = useCallback(
    (productId: number) => {
      onAddToWishlist?.(productId)
    },
    [onAddToWishlist]
  )

  if (loading) {
    return <LoadingSpinner tip="Loading products..." />
  }

  if (products.length === 0) {
    return (
      <Empty
        description="No products found"
        image={Empty.PRESENTED_IMAGE_SIMPLE}
      />
    )
  }

  return (
    <Row gutter={[16, 16]}>
      {products.map((product) => (
        <Col key={product.id} xs={24} sm={12} md={8} lg={span}>
          <ProductCard
            product={product}
            onAddToCart={handleAddToCart}
            onViewDetails={handleViewDetails}
            onAddToWishlist={handleAddToWishlist}
          />
        </Col>
      ))}
    </Row>
  )
})

ProductList.displayName = 'ProductList'

export default ProductList

