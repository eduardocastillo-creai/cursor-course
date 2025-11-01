/**
 * Orders feature public API
 * Exports only the components and hooks that should be used by other features
 */

// Provider (must be used at app level)
export { CartProvider } from './store/CartContext'

// Pages (for lazy loading)
export { default as CartPage } from './pages/CartPage'
export { default as CheckoutPage } from './pages/CheckoutPage'
export { default as OrdersPage } from './pages/OrdersPage'

// Components
export { default as CartItem } from './components/CartItem/CartItem'
export { default as CartSummary } from './components/CartSummary/CartSummary'
export { default as CheckoutForm } from './components/CheckoutForm/CheckoutForm'

// Hooks
export { useCart } from './hooks/useCart'
export { useOrders } from './hooks/useOrders'

// Services (for advanced use cases)
export { ordersService } from './services/ordersService'

// Types
export type {
  CartItem,
  Order,
  OrderItem,
  OrderFilters,
  ShippingAddress,
  CreateOrderDTO,
} from './types/orders.types'

