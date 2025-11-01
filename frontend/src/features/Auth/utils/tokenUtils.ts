/**
 * Token management utilities
 * Handles JWT token storage, validation, and parsing
 */

const TOKEN_KEY = 'auth_token'
const REFRESH_TOKEN_KEY = 'refresh_token'

export interface TokenPayload {
  userId: number
  email: string
  role?: string
  exp: number
  iat: number
}

/**
 * Token utilities for managing authentication tokens
 */
export const tokenUtils = {
  /**
   * Store access token in localStorage
   */
  setToken(token: string): void {
    localStorage.setItem(TOKEN_KEY, token)
  },

  /**
   * Get access token from localStorage
   */
  getToken(): string | null {
    return localStorage.getItem(TOKEN_KEY)
  },

  /**
   * Remove access token from localStorage
   */
  removeToken(): void {
    localStorage.removeItem(TOKEN_KEY)
  },

  /**
   * Store refresh token in localStorage
   */
  setRefreshToken(token: string): void {
    localStorage.setItem(REFRESH_TOKEN_KEY, token)
  },

  /**
   * Get refresh token from localStorage
   */
  getRefreshToken(): string | null {
    return localStorage.getItem(REFRESH_TOKEN_KEY)
  },

  /**
   * Remove refresh token from localStorage
   */
  removeRefreshToken(): void {
    localStorage.removeItem(REFRESH_TOKEN_KEY)
  },

  /**
   * Remove all authentication tokens
   */
  clearAllTokens(): void {
    this.removeToken()
    this.removeRefreshToken()
  },

  /**
   * Check if token is valid (not expired)
   */
  isTokenValid(token: string): boolean {
    try {
      const payload = this.parseToken(token)
      if (!payload || !payload.exp) {
        return false
      }

      // Check if token is expired (with 60 second buffer)
      const expiryTime = payload.exp * 1000
      const now = Date.now()
      return expiryTime > now + 60000 // 60 second buffer
    } catch {
      return false
    }
  },

  /**
   * Parse JWT token payload
   */
  parseToken(token: string): TokenPayload | null {
    try {
      const base64Url = token.split('.')[1]
      if (!base64Url) {
        return null
      }

      const base64 = base64Url.replace(/-/g, '+').replace(/_/g, '/')
      const jsonPayload = decodeURIComponent(
        atob(base64)
          .split('')
          .map((c) => `%${`00${c.charCodeAt(0).toString(16)}`.slice(-2)}`)
          .join('')
      )

      return JSON.parse(jsonPayload) as TokenPayload
    } catch {
      return null
    }
  },

  /**
   * Get token expiration time
   */
  getTokenExpiry(token: string): Date | null {
    const payload = this.parseToken(token)
    if (!payload || !payload.exp) {
      return null
    }
    return new Date(payload.exp * 1000)
  },

  /**
   * Check if token is expired
   */
  isTokenExpired(token: string): boolean {
    return !this.isTokenValid(token)
  },
}

