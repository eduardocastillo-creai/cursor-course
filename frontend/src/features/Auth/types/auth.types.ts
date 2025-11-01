/**
 * Authentication feature TypeScript types
 */

export interface User {
  id: number
  email: string
  firstName: string
  lastName: string
  role?: 'admin' | 'customer'
  isActive?: boolean
  createdAt?: string
  updatedAt?: string
}

export interface LoginDTO {
  email: string
  password: string
  rememberMe?: boolean
}

export interface RegisterDTO {
  email: string
  password: string
  firstName: string
  lastName: string
}

export interface AuthResponse {
  accessToken: string
  refreshToken?: string
  user: User
  expiresIn?: number
}

export interface TokenPayload {
  userId: number
  email: string
  role?: string
  exp: number
  iat: number
}

