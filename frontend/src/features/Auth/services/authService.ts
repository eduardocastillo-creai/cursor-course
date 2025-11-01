import { apiClient } from '@shared/services/apiClient'
import type { LoginDTO, RegisterDTO, AuthResponse } from '../types/auth.types'

/**
 * Authentication API service layer
 * Handles all authentication-related API calls
 */
export const authService = {
  /**
   * Login user with email and password
   */
  async login(credentials: LoginDTO): Promise<AuthResponse> {
    const response = await apiClient.post<AuthResponse>('/api/v1/auth/login', credentials)
    
    // Store tokens
    if (response.accessToken) {
      apiClient.setAuthToken(response.accessToken)
    }
    if (response.refreshToken) {
      apiClient.setRefreshToken(response.refreshToken)
    }
    
    return response
  },

  /**
   * Register new user
   */
  async register(data: RegisterDTO): Promise<AuthResponse> {
    const response = await apiClient.post<AuthResponse>('/api/v1/auth/register', data)
    
    // Store tokens
    if (response.accessToken) {
      apiClient.setAuthToken(response.accessToken)
    }
    if (response.refreshToken) {
      apiClient.setRefreshToken(response.refreshToken)
    }
    
    return response
  },

  /**
   * Refresh access token using refresh token
   */
  async refreshToken(refreshToken: string): Promise<AuthResponse> {
    const response = await apiClient.post<AuthResponse>('/api/v1/auth/refresh', {
      refreshToken,
    })
    
    // Update tokens
    if (response.accessToken) {
      apiClient.setAuthToken(response.accessToken)
    }
    if (response.refreshToken) {
      apiClient.setRefreshToken(response.refreshToken)
    }
    
    return response
  },

  /**
   * Logout user (clear tokens on client side)
   * Note: Backend logout endpoint may be called if needed
   */
  async logout(): Promise<void> {
    apiClient.removeAuthToken()
    apiClient.removeRefreshToken()
    
    // Optional: Call backend logout endpoint if needed
    try {
      await apiClient.post('/api/v1/auth/logout')
    } catch (error) {
      // Ignore errors on logout
      console.warn('Logout endpoint error:', error)
    }
  },

  /**
   * Get current user profile
   */
  async getCurrentUser(): Promise<AuthResponse['user']> {
    return apiClient.get<AuthResponse['user']>('/api/v1/auth/me')
  },
}

