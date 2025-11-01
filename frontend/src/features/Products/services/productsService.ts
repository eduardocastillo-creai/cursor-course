import { apiClient } from '@shared/services/apiClient'
import type { Product, ProductFilters, CreateProductDTO, UpdateProductDTO, ProductListResponse } from '../types/products.types'

/**
 * Products API service layer
 * Handles all API calls related to products
 */
export const productsService = {
  /**
   * Get all products with optional filters
   */
  async getAll(filters?: ProductFilters): Promise<Product[]> {
    return apiClient.get<Product[]>('/api/v1/products', {
      params: filters,
    })
  },

  /**
   * Get products with pagination
   */
  async getPaginated(
    page: number = 1,
    limit: number = 20,
    filters?: ProductFilters
  ): Promise<ProductListResponse> {
    return apiClient.get<ProductListResponse>('/api/v1/products', {
      params: {
        page,
        limit,
        ...filters,
      },
    })
  },

  /**
   * Get a single product by ID
   */
  async getById(id: number): Promise<Product> {
    return apiClient.get<Product>(`/api/v1/products/${id}`)
  },

  /**
   * Create a new product
   */
  async create(data: CreateProductDTO): Promise<Product> {
    return apiClient.post<Product>('/api/v1/products', data)
  },

  /**
   * Update an existing product
   */
  async update(id: number, data: UpdateProductDTO): Promise<Product> {
    return apiClient.put<Product>(`/api/v1/products/${id}`, data)
  },

  /**
   * Delete a product (soft delete)
   */
  async delete(id: number): Promise<void> {
    return apiClient.delete(`/api/v1/products/${id}`)
  },

  /**
   * Search products by query
   */
  async search(query: string): Promise<Product[]> {
    return apiClient.get<Product[]>('/api/v1/products/search', {
      params: { q: query },
    })
  },
}

