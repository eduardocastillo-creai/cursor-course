import React, { createContext, useContext, useReducer, useCallback, useEffect } from 'react'
import { authReducer, type AuthState } from './authReducer'
import { authService } from '../services/authService'
import { tokenUtils } from '../utils/tokenUtils'
import type { LoginDTO, RegisterDTO, User } from '../types/auth.types'

const initialState: AuthState = {
  user: null,
  token: null,
  refreshToken: null,
  isAuthenticated: false,
  isLoading: true, // Start with loading to check for existing token
  error: null,
}

interface AuthContextValue extends AuthState {
  login: (credentials: LoginDTO) => Promise<void>
  register: (data: RegisterDTO) => Promise<void>
  logout: () => Promise<void>
  updateUser: (user: User) => void
  clearError: () => void
}

const AuthContext = createContext<AuthContextValue | null>(null)

/**
 * Auth Provider component
 * Manages authentication state and provides auth methods to children
 */
export const AuthProvider: React.FC<{ children: React.ReactNode }> = ({ children }) => {
  const [state, dispatch] = useReducer(authReducer, initialState)

  // Check for existing token on mount
  useEffect(() => {
    const checkAuth = async () => {
      const token = tokenUtils.getToken()
      const refreshToken = tokenUtils.getRefreshToken()

      if (token && tokenUtils.isTokenValid(token)) {
        try {
          // Fetch user profile with valid token
          const user = await authService.getCurrentUser()
          dispatch({
            type: 'AUTH_SUCCESS',
            payload: {
              user,
              token,
              refreshToken: refreshToken || undefined,
            },
          })
        } catch (error) {
          // Token is invalid, clear it
          tokenUtils.clearAllTokens()
          dispatch({ type: 'AUTH_LOGOUT' })
        }
      } else {
        // No valid token
        dispatch({ type: 'AUTH_LOGOUT' })
      }
    }

    checkAuth()
  }, [])

  const login = useCallback(async (credentials: LoginDTO) => {
    dispatch({ type: 'AUTH_START' })
    try {
      const response = await authService.login(credentials)
      dispatch({
        type: 'AUTH_SUCCESS',
        payload: {
          user: response.user,
          token: response.accessToken,
          refreshToken: response.refreshToken,
        },
      })
    } catch (error: any) {
      const errorMessage = error?.message || 'Login failed. Please check your credentials.'
      dispatch({ type: 'AUTH_FAILURE', error: errorMessage })
      throw error
    }
  }, [])

  const register = useCallback(async (data: RegisterDTO) => {
    dispatch({ type: 'AUTH_START' })
    try {
      const response = await authService.register(data)
      dispatch({
        type: 'AUTH_SUCCESS',
        payload: {
          user: response.user,
          token: response.accessToken,
          refreshToken: response.refreshToken,
        },
      })
    } catch (error: any) {
      const errorMessage = error?.message || 'Registration failed. Please try again.'
      dispatch({ type: 'AUTH_FAILURE', error: errorMessage })
      throw error
    }
  }, [])

  const logout = useCallback(async () => {
    try {
      await authService.logout()
    } catch (error) {
      // Ignore logout errors
      console.warn('Logout error:', error)
    } finally {
      tokenUtils.clearAllTokens()
      dispatch({ type: 'AUTH_LOGOUT' })
    }
  }, [])

  const updateUser = useCallback((user: User) => {
    dispatch({ type: 'AUTH_UPDATE_USER', payload: { user } })
  }, [])

  const clearError = useCallback(() => {
    dispatch({ type: 'AUTH_CLEAR_ERROR' })
  }, [])

  const value: AuthContextValue = {
    ...state,
    login,
    register,
    logout,
    updateUser,
    clearError,
  }

  return <AuthContext.Provider value={value}>{children}</AuthContext.Provider>
}

/**
 * Hook to access authentication context
 * Must be used within AuthProvider
 */
export const useAuth = (): AuthContextValue => {
  const context = useContext(AuthContext)
  if (!context) {
    throw new Error('useAuth must be used within AuthProvider')
  }
  return context
}

