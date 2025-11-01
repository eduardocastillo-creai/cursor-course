/**
 * Auth feature public API
 * Exports only the components and hooks that should be used by other features
 */

// Provider (must be used at app level)
export { AuthProvider } from './store/AuthContext'

// Pages (for lazy loading)
export { default as LoginPage } from './pages/LoginPage'
export { default as RegisterPage } from './pages/RegisterPage'

// Components
export { ProtectedRoute } from './components/ProtectedRoute'
export { default as LoginForm } from './components/LoginForm'
export { default as RegisterForm } from './components/RegisterForm'

// Hooks
export { useAuth } from './hooks/useAuth'

// Services (for advanced use cases)
export { authService } from './services/authService'

// Utils
export { tokenUtils } from './utils/tokenUtils'

// Types
export type {
  User,
  LoginDTO,
  RegisterDTO,
  AuthResponse,
  TokenPayload,
} from './types/auth.types'

