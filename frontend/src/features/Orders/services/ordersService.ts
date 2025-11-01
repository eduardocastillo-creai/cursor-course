import { apiClient } from '@shared/services/apiClient'
import type { Order, CreateOrderDTO, OrderFilters } from '../types/orders.types'

/**
 * Orders API service layer
 * Handles all API calls related to orders
 */
export const ordersService = {
  /**
   * Get all orders for the current user
   */
  async getAll(filters?: OrderFilters): Promise<Order[]> {
    return apiClient.get<Order[]>('/api/v1/orders', {
      params: filters,
    })
  },

  /**
   * Get a single order by ID
   */
  async getById(id: number): Promise<Order> {
    return apiClient.get<Order>(`/api/v1/orders/${id}`)
  },

  /**
   * Create a new order
   */
  async create(data: CreateOrderDTO): Promise<Order> {
    return apiClient.post<Order>('/api/v1/orders', data)
  },

  /**
   * Cancel an order
   */
  async cancel(id: number): Promise<Order> {
    return apiClient.patch<Order>(`/api/v1/orders/${id}/cancel`, {})
  },

  /**
   * Get order tracking information
   */
  async getTracking(id: number): Promise<{ trackingNumber: string; status: string }> {
    return apiClient.get(`/api/v1/orders/${id}/tracking`)
  },
}

