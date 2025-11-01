import React, { useCallback } from 'react'
import { useNavigate } from 'react-router-dom'
import RegisterForm from '../components/RegisterForm'

/**
 * Registration page
 * Handles new user registration
 * 
 * @example
 * ```tsx
 * <Route path="/register" element={<RegisterPage />} />
 * ```
 */
const RegisterPage: React.FC = () => {
  const navigate = useNavigate()

  const handleSuccess = useCallback(() => {
    // Redirect to home after successful registration
    navigate('/', { replace: true })
  }, [navigate])

  const handleNavigateToLogin = useCallback(() => {
    navigate('/login')
  }, [navigate])

  return (
    <RegisterForm
      onSuccess={handleSuccess}
      onNavigateToLogin={handleNavigateToLogin}
    />
  )
}

export default RegisterPage

