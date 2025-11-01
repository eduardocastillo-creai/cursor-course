import { useApi } from '@shared/hooks/useApi'
import { productsService } from '../services/productsService'
import type { Product } from '../types/products.types'

interface UseProductOptions {
  immediate?: boolean
}

/**
 * Hook for fetching a single product by ID
 * 
 * @example
 * ```tsx
 * const { product, loading, error, refetch } = useProduct(productId, {
 *   immediate: true
 * })
 * ```
 */
export function useProduct(
  productId: number | null,
  options: UseProductOptions = { immediate: true }
) {
  const { immediate = true } = options

  const { data, loading, error, refetch } = useApi<Product | null>(
    async () => {
      if (!productId) return null
      return productsService.getById(productId)
    },
    { immediate: immediate && !!productId }
  )

  return {
    product: data,
    loading,
    error,
    refetch,
  }
}

