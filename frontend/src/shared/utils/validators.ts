/**
 * Validation utilities for form inputs and data
 */

/**
 * Email validation regex pattern
 */
const EMAIL_REGEX = /^[^\s@]+@[^\s@]+\.[^\s@]+$/

/**
 * Validate email format
 * 
 * @param email - Email string to validate
 * @returns true if email is valid, false otherwise
 * 
 * @example
 * ```ts
 * isValidEmail('user@example.com') // true
 * isValidEmail('invalid-email') // false
 * ```
 */
export function isValidEmail(email: string): boolean {
  return EMAIL_REGEX.test(email.trim())
}

/**
 * Validate password strength
 * 
 * @param password - Password to validate
 * @param minLength - Minimum length (default: 8)
 * @returns Object with isValid flag and error message
 * 
 * @example
 * ```ts
 * validatePassword('weak') // { isValid: false, error: 'Password must be at least 8 characters' }
 * validatePassword('StrongP@ss123') // { isValid: true, error: null }
 * ```
 */
export function validatePassword(
  password: string,
  minLength: number = 8
): { isValid: boolean; error: string | null } {
  if (password.length < minLength) {
    return {
      isValid: false,
      error: `Password must be at least ${minLength} characters`,
    }
  }

  if (!/[a-z]/.test(password)) {
    return {
      isValid: false,
      error: 'Password must contain at least one lowercase letter',
    }
  }

  if (!/[A-Z]/.test(password)) {
    return {
      isValid: false,
      error: 'Password must contain at least one uppercase letter',
    }
  }

  if (!/[0-9]/.test(password)) {
    return {
      isValid: false,
      error: 'Password must contain at least one number',
    }
  }

  return { isValid: true, error: null }
}

/**
 * Validate that a string is not empty
 * 
 * @param value - String to validate
 * @param fieldName - Name of the field for error message (default: 'Field')
 * @returns Error message or null if valid
 * 
 * @example
 * ```ts
 * validateRequired('', 'Name') // "Name is required"
 * validateRequired('John') // null
 * ```
 */
export function validateRequired(
  value: string,
  fieldName: string = 'Field'
): string | null {
  if (!value || value.trim().length === 0) {
    return `${fieldName} is required`
  }
  return null
}

/**
 * Validate string length
 * 
 * @param value - String to validate
 * @param min - Minimum length
 * @param max - Maximum length
 * @param fieldName - Name of the field for error message
 * @returns Error message or null if valid
 * 
 * @example
 * ```ts
 * validateLength('hi', 3, 10, 'Username') // "Username must be between 3 and 10 characters"
 * validateLength('username', 3, 10, 'Username') // null
 * ```
 */
export function validateLength(
  value: string,
  min: number,
  max: number,
  fieldName: string = 'Field'
): string | null {
  if (value.length < min) {
    return `${fieldName} must be at least ${min} characters`
  }
  if (value.length > max) {
    return `${fieldName} must be no more than ${max} characters`
  }
  return null
}

/**
 * Validate URL format
 * 
 * @param url - URL string to validate
 * @returns true if URL is valid, false otherwise
 * 
 * @example
 * ```ts
 * isValidUrl('https://example.com') // true
 * isValidUrl('not-a-url') // false
 * ```
 */
export function isValidUrl(url: string): boolean {
  try {
    new URL(url)
    return true
  } catch {
    return false
  }
}

/**
 * Validate phone number format (basic validation)
 * 
 * @param phone - Phone number to validate
 * @returns true if phone format is valid, false otherwise
 * 
 * @example
 * ```ts
 * isValidPhone('+1234567890') // true
 * isValidPhone('123-456-7890') // true
 * isValidPhone('invalid') // false
 * ```
 */
export function isValidPhone(phone: string): boolean {
  // Remove common separators and allow + prefix
  const cleaned = phone.replace(/[\s\-\(\)]/g, '')
  // Match formats: +1234567890, 1234567890, (123) 456-7890
  return /^\+?[1-9]\d{9,14}$/.test(cleaned)
}

/**
 * Validate credit card number using Luhn algorithm
 * 
 * @param cardNumber - Credit card number to validate
 * @returns true if card number is valid, false otherwise
 * 
 * @example
 * ```ts
 * isValidCreditCard('4532015112830366') // true
 * isValidCreditCard('1234567890123456') // false
 * ```
 */
export function isValidCreditCard(cardNumber: string): boolean {
  const cleaned = cardNumber.replace(/\s/g, '')
  
  if (!/^\d+$/.test(cleaned)) {
    return false
  }

  // Luhn algorithm
  let sum = 0
  let isEven = false

  for (let i = cleaned.length - 1; i >= 0; i--) {
    let digit = parseInt(cleaned[i], 10)

    if (isEven) {
      digit *= 2
      if (digit > 9) {
        digit -= 9
      }
    }

    sum += digit
    isEven = !isEven
  }

  return sum % 10 === 0
}

