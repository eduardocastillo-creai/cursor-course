/**
 * Products feature public API
 * Exports only the components and hooks that should be used by other features
 */

// Pages (for lazy loading, import directly in App.tsx)
export { default as ProductsPage } from './pages/ProductsPage'
export { default as ProductDetailPage } from './pages/ProductDetailPage'

// Hooks
export { useProducts } from './hooks/useProducts'
export { useProduct } from './hooks/useProduct'

// Services (for advanced use cases)
export { productsService } from './services/productsService'

// Types
export type {
  Product,
  ProductFilters,
  CreateProductDTO,
  UpdateProductDTO,
  ProductListResponse,
} from './types/products.types'

