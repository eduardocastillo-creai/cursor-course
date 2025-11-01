import { useState, useEffect, useCallback } from 'react'

interface UseApiOptions<T> {
  immediate?: boolean
  onSuccess?: (data: T) => void
  onError?: (error: Error) => void
}

interface AsyncState<T> {
  data: T | null
  loading: boolean
  error: Error | null
}

/**
 * Generic hook for API calls with loading and error states
 * 
 * @template T - The type of data returned by the API call
 * @param apiCall - Function that returns a Promise with the API data
 * @param options - Configuration options (immediate execution, callbacks)
 * @returns Object with data, loading, error states and execute/refetch functions
 * 
 * @example
 * ```tsx
 * const { data, loading, error, refetch } = useApi(
 *   () => productsService.getAll(),
 *   { immediate: true }
 * )
 * ```
 */
export function useApi<T>(
  apiCall: () => Promise<T>,
  options: UseApiOptions<T> = { immediate: true }
) {
  const [state, setState] = useState<AsyncState<T>>({
    data: null,
    loading: false,
    error: null,
  })

  const execute = useCallback(async () => {
    setState((prev: AsyncState<T>) => ({ ...prev, loading: true, error: null }))
    
    try {
      const result = await apiCall()
      setState({
        data: result,
        loading: false,
        error: null,
      })
      
      options.onSuccess?.(result)
      return result
    } catch (err) {
      const error = err instanceof Error ? err : new Error('Unknown error')
      setState({
        data: null,
        loading: false,
        error,
      })
      
      options.onError?.(error)
      throw error
    }
  }, [apiCall, options])

  useEffect(() => {
    if (options.immediate) {
      execute()
    }
  }, [execute, options.immediate])

  return {
    ...state,
    execute,
    refetch: execute,
  }
}

