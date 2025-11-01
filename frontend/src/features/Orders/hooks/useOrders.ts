import { useApi } from '@shared/hooks/useApi'
import { ordersService } from '../services/ordersService'
import type { Order, OrderFilters } from '../types/orders.types'

interface UseOrdersOptions {
  filters?: OrderFilters
  immediate?: boolean
}

/**
 * Hook for fetching and managing orders list
 * 
 * @example
 * ```tsx
 * const { orders, loading, error, refetch } = useOrders({
 *   filters: { status: 'pending' },
 *   immediate: true
 * })
 * ```
 */
export function useOrders(options: UseOrdersOptions = { immediate: true }) {
  const { filters, immediate = true } = options

  const { data, loading, error, refetch } = useApi<Order[]>(
    () => ordersService.getAll(filters),
    { immediate }
  )

  return {
    orders: data || [],
    loading,
    error,
    refetch,
  }
}

