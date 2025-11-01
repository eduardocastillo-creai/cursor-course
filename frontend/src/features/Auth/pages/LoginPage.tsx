import React, { useCallback } from 'react'
import { useNavigate, useLocation } from 'react-router-dom'
import LoginForm from '../components/LoginForm'

/**
 * Login page
 * Handles user authentication
 * 
 * @example
 * ```tsx
 * <Route path="/login" element={<LoginPage />} />
 * ```
 */
const LoginPage: React.FC = () => {
  const navigate = useNavigate()
  const location = useLocation()

  // Get the location user was trying to access before login
  const from = (location.state as any)?.from?.pathname || '/'

  const handleSuccess = useCallback(() => {
    // Redirect to the page user was trying to access, or home
    navigate(from, { replace: true })
  }, [navigate, from])

  const handleNavigateToRegister = useCallback(() => {
    navigate('/register')
  }, [navigate])

  return (
    <LoginForm
      onSuccess={handleSuccess}
      onNavigateToRegister={handleNavigateToRegister}
    />
  )
}

export default LoginPage

