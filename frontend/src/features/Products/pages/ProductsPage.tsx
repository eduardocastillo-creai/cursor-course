import React, { useState, useCallback } from 'react'
import { useNavigate } from 'react-router-dom'
import { Typography } from 'antd'
import { useProducts } from '../hooks/useProducts'
import { useCart } from '@features/Orders'
import ProductList from '../components/ProductList/ProductList'
import ProductFilters from '../components/ProductFilters/ProductFilters'
import type { Product, ProductFilters as ProductFiltersType } from '../types/products.types'

const { Title } = Typography

/**
 * Products page - displays list of products with filtering
 * 
 * @example
 * ```tsx
 * <Route path="/products" element={<ProductsPage />} />
 * ```
 */
const ProductsPage: React.FC = () => {
  const navigate = useNavigate()
  const { addItem } = useCart()
  const [filters, setFilters] = useState<ProductFiltersType>({})

  const { products, loading, error } = useProducts({
    filters,
    immediate: true,
  })

  const handleFiltersChange = useCallback((newFilters: ProductFiltersType) => {
    setFilters(newFilters)
  }, [])

  const handleViewDetails = useCallback((productId: number) => {
    navigate(`/products/${productId}`)
  }, [navigate])

  const handleAddToCart = useCallback((product: Product) => {
    addItem(product, 1)
  }, [addItem])

  const handleAddToWishlist = useCallback((productId: number) => {
    // Will be implemented when Wishlist feature is ready
    console.log('Add to wishlist:', productId)
  }, [])

  // Extract unique categories from products for filter dropdown
  const categories = React.useMemo(() => {
    const categorySet = new Set<string>()
    products.forEach((product) => {
      if (product.category) {
        categorySet.add(product.category)
      }
    })
    return Array.from(categorySet).sort()
  }, [products])

  if (error) {
    return (
      <div style={{ padding: '2rem', textAlign: 'center' }}>
        <Title level={3}>Error loading products</Title>
        <p>{error.message}</p>
      </div>
    )
  }

  return (
    <div style={{ padding: '1.5rem' }}>
      <Title level={2} style={{ marginBottom: '1.5rem' }}>
        Products
      </Title>

      <ProductFilters
        onFiltersChange={handleFiltersChange}
        categories={categories}
        initialFilters={filters}
      />

      <ProductList
        products={products}
        loading={loading}
        onAddToCart={handleAddToCart}
        onViewDetails={handleViewDetails}
        onAddToWishlist={handleAddToWishlist}
        columns={4}
      />
    </div>
  )
}

export default ProductsPage

