import axios, { AxiosInstance, AxiosRequestConfig, AxiosResponse, AxiosError } from 'axios'
import type { ApiError } from '@shared/types'

interface TokenRefreshResponse {
  accessToken: string
  refreshToken?: string
  expiresIn?: number
}

class ApiClient {
  private client: AxiosInstance
  private refreshTokenPromise: Promise<string> | null = null
  private readonly baseURL: string

  constructor(baseURL: string = import.meta.env.VITE_API_URL || 'http://localhost:8000') {
    this.baseURL = baseURL
    this.client = axios.create({
      baseURL,
      timeout: 10000,
      headers: {
        'Content-Type': 'application/json',
      },
      withCredentials: false,
      validateStatus: (status) => status < 500, // Don't throw on 4xx
    })

    this.setupInterceptors()
  }

  private setupInterceptors(): void {
    // Request interceptor - add token and request metadata
    this.client.interceptors.request.use(
      (config) => {
        const token = this.getAuthToken()
        if (token && this.isTokenValid(token)) {
          config.headers.Authorization = `Bearer ${token}`
        }

        // Add request ID for tracing
        config.headers['X-Request-ID'] = this.generateRequestId()

        // Add timestamp for performance tracking
        ;(config as any).metadata = { startTime: Date.now() }

        return config
      },
      (error) => {
        console.error('Request interceptor error:', error)
        return Promise.reject(error)
      }
    )

    // Response interceptor - handle errors and token refresh
    this.client.interceptors.response.use(
      (response: AxiosResponse) => {
        // Log response time if available
        const metadata = (response.config as any).metadata
        if (metadata?.startTime) {
          const duration = Date.now() - metadata.startTime
          if (duration > 1000) {
            console.warn(`Slow API request: ${response.config.url} took ${duration}ms`)
          }
        }

        return response
      },
      async (error: AxiosError) => {
        const originalRequest = error.config as any

        // Handle 401 - try token refresh
        if (error.response?.status === 401 && !originalRequest._retry) {
          originalRequest._retry = true

          try {
            const newToken = await this.refreshAccessToken()
            if (newToken) {
              this.setAuthToken(newToken)
              originalRequest.headers.Authorization = `Bearer ${newToken}`
              return this.client(originalRequest)
            }
          } catch (refreshError) {
            // Refresh failed, clear tokens and redirect to login
            this.removeAuthToken()
            this.removeRefreshToken()
            // Redirect will be handled by ProtectedRoute component
            return Promise.reject(refreshError)
          }
        }

        // Transform error for consistent handling
        const apiError: ApiError = {
          message:
            (error.response?.data as any)?.detail ||
            (error.response?.data as any)?.message ||
            error.message ||
            'Unknown error',
          status: error.response?.status || 500,
          details: error.response?.data,
        }

        // Handle specific error status codes
        if (apiError.status === 403) {
          apiError.message = 'You do not have permission to perform this action'
        } else if (apiError.status === 404) {
          apiError.message = 'Resource not found'
        } else if (apiError.status === 429) {
          apiError.message = 'Too many requests. Please try again later.'
        } else if (apiError.status === 500) {
          apiError.message = 'Server error. Please try again later.'
        }

        return Promise.reject(apiError)
      }
    )
  }

  private async refreshAccessToken(): Promise<string> {
    // Prevent multiple simultaneous refresh requests
    if (this.refreshTokenPromise) {
      return this.refreshTokenPromise
    }

    const refreshToken = this.getRefreshToken()
    if (!refreshToken) {
      throw new Error('No refresh token available')
    }

    this.refreshTokenPromise = this.client
      .post<TokenRefreshResponse>('/api/v1/auth/refresh', {
        refreshToken,
      })
      .then((response) => {
        this.refreshTokenPromise = null
        return response.data.accessToken
      })
      .catch((error) => {
        this.refreshTokenPromise = null
        throw error
      })

    return this.refreshTokenPromise
  }

  private isTokenValid(token: string): boolean {
    try {
      const payload = JSON.parse(atob(token.split('.')[1]))
      const expiry = payload.exp * 1000
      return expiry > Date.now()
    } catch {
      return false
    }
  }

  private generateRequestId(): string {
    return `${Date.now()}-${Math.random().toString(36).substring(7)}`
  }

  async get<T>(url: string, config?: AxiosRequestConfig): Promise<T> {
    const response = await this.client.get<T>(url, config)
    return response.data
  }

  async post<T>(url: string, data?: any, config?: AxiosRequestConfig): Promise<T> {
    const response = await this.client.post<T>(url, data, config)
    return response.data
  }

  async put<T>(url: string, data?: any, config?: AxiosRequestConfig): Promise<T> {
    const response = await this.client.put<T>(url, data, config)
    return response.data
  }

  async patch<T>(url: string, data?: any, config?: AxiosRequestConfig): Promise<T> {
    const response = await this.client.patch<T>(url, data, config)
    return response.data
  }

  async delete<T>(url: string, config?: AxiosRequestConfig): Promise<T> {
    const response = await this.client.delete<T>(url, config)
    return response.data
  }

  setAuthToken(token: string): void {
    localStorage.setItem('auth_token', token)
  }

  removeAuthToken(): void {
    localStorage.removeItem('auth_token')
  }

  getAuthToken(): string | null {
    return localStorage.getItem('auth_token')
  }

  setRefreshToken(token: string): void {
    localStorage.setItem('refresh_token', token)
  }

  removeRefreshToken(): void {
    localStorage.removeItem('refresh_token')
  }

  getRefreshToken(): string | null {
    return localStorage.getItem('refresh_token')
  }
}

export const apiClient = new ApiClient()
export default apiClient