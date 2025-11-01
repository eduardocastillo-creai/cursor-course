import React, { Suspense, lazy } from 'react'
import { BrowserRouter as Router, Routes, Route } from 'react-router-dom'
import { Layout } from 'antd'
import AppHeader from '@shared/components/Layout/Header'
import ErrorBoundary from '@shared/components/ErrorBoundary'
import LoadingSpinner from '@shared/components/LoadingSpinner'

const { Content, Footer } = Layout

// Lazy load pages for code splitting
const HomePage = lazy(() => import('./pages/HomePage'))
const ProductsPage = lazy(() => import('@features/Products').then(module => ({ default: module.ProductsPage })))
const ProductDetailPage = lazy(() => import('@features/Products').then(module => ({ default: module.ProductDetailPage })))
const LoginPage = lazy(() => import('@features/Auth').then(module => ({ default: module.LoginPage })))
const RegisterPage = lazy(() => import('@features/Auth').then(module => ({ default: module.RegisterPage })))
const CartPage = lazy(() => import('@features/Orders').then(module => ({ default: module.CartPage })))
const CheckoutPage = lazy(() => import('@features/Orders').then(module => ({ default: module.CheckoutPage })))
const OrdersPage = lazy(() => import('@features/Orders').then(module => ({ default: module.OrdersPage })))

const App: React.FC = () => {
  return (
    <Router>
      <ErrorBoundary>
        <Layout style={{ minHeight: '100vh' }}>
          <AppHeader />
          
          <Content style={{ padding: '24px 50px' }}>
            <Suspense fallback={<LoadingSpinner fullScreen tip="Loading page..." />}>
              <ErrorBoundary>
                <Routes>
                  <Route path="/" element={<HomePage />} />
                  {/* Products routes - Phase 4.2 */}
                  <Route path="/products" element={<ProductsPage />} />
                  <Route path="/products/:id" element={<ProductDetailPage />} />
                  {/* Auth routes - Phase 4.3 */}
                  <Route path="/login" element={<LoginPage />} />
                  <Route path="/register" element={<RegisterPage />} />
                  {/* Orders routes - Phase 4.4 */}
                  <Route path="/cart" element={<CartPage />} />
                  <Route path="/checkout" element={<CheckoutPage />} />
                  <Route path="/orders" element={<OrdersPage />} />
                  
                  {/* 404 route */}
                  <Route
                    path="*"
                    element={
                      <div style={{ textAlign: 'center', padding: '4rem' }}>
                        <h1>404 - Page Not Found</h1>
                        <p>The page you're looking for doesn't exist.</p>
                      </div>
                    }
                  />
                </Routes>
              </ErrorBoundary>
            </Suspense>
          </Content>
          
          <Footer style={{ textAlign: 'center', background: '#f0f2f5' }}>
            E-commerce Evolution ©2024 - Learning Project
          </Footer>
        </Layout>
      </ErrorBoundary>
    </Router>
  )
}

export default App
