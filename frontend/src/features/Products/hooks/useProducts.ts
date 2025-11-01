import { useMemo } from 'react'
import { useApi } from '@shared/hooks/useApi'
import { productsService } from '../services/productsService'
import type { Product, ProductFilters } from '../types/products.types'

interface UseProductsOptions {
  filters?: ProductFilters
  immediate?: boolean
}

/**
 * Hook for fetching and managing products list
 * 
 * @example
 * ```tsx
 * const { products, loading, error, refetch } = useProducts({
 *   filters: { category: 'Electronics' },
 *   immediate: true
 * })
 * ```
 */
export function useProducts(options: UseProductsOptions = { immediate: true }) {
  const { filters, immediate = true } = options

  const { data, loading, error, refetch } = useApi<Product[]>(
    () => productsService.getAll(filters),
    { immediate }
  )

  const products = useMemo(() => data || [], [data])

  return {
    products,
    loading,
    error,
    refetch,
  }
}

