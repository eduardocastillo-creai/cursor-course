/**
 * Products feature TypeScript types
 */

export interface Product {
  id: number
  name: string
  price: number
  stock: number
  category: string
  description?: string
  imageUrl?: string
  isActive?: boolean
  createdAt?: string
  updatedAt?: string
}

export interface ProductFilters {
  category?: string
  minPrice?: number
  maxPrice?: number
  search?: string
  sortBy?: 'name' | 'price' | 'createdAt'
  sortOrder?: 'asc' | 'desc'
}

export interface CreateProductDTO {
  name: string
  price: number
  stock: number
  category: string
  description?: string
  imageUrl?: string
}

export interface UpdateProductDTO {
  name?: string
  price?: number
  stock?: number
  category?: string
  description?: string
  imageUrl?: string
  isActive?: boolean
}

export interface ProductListResponse {
  products: Product[]
  total: number
  page: number
  limit: number
  totalPages: number
}

