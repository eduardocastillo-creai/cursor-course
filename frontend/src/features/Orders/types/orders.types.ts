/**
 * Orders feature TypeScript types
 */

import type { Product } from '@features/Products/types/products.types'

export interface CartItem {
  product: Product
  quantity: number
  addedAt?: string
}

export interface OrderItem {
  id?: number
  productId: number
  productName: string
  quantity: number
  unitPrice: number
  totalPrice: number
  productImageUrl?: string
}

export interface Order {
  id?: number
  userId: number
  items: OrderItem[]
  subtotal: number
  taxAmount: number
  shippingAmount: number
  totalAmount: number
  status: 'pending' | 'confirmed' | 'processing' | 'shipped' | 'delivered' | 'cancelled'
  shippingAddress: ShippingAddress
  paymentMethod: string
  trackingNumber?: string
  createdAt?: string
  updatedAt?: string
}

export interface ShippingAddress {
  street: string
  city: string
  state: string
  zipCode: string
  country: string
}

export interface CreateOrderDTO {
  items: Array<{
    productId: number
    quantity: number
  }>
  shippingAddress: ShippingAddress
  paymentMethod: string
}

export interface OrderFilters {
  status?: Order['status']
  startDate?: string
  endDate?: string
}

