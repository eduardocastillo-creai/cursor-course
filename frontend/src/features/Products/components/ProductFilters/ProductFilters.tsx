import React, { memo, useCallback, useState } from 'react'
import { Card, Input, Select, Button, Space } from 'antd'
import { SearchOutlined, ClearOutlined } from '@ant-design/icons'
import { useDebounce } from '@shared/hooks/useDebounce'
import type { ProductFilters } from '../../types/products.types'

const { Search } = Input
const { Option } = Select

interface ProductFiltersProps {
  onFiltersChange: (filters: ProductFilters) => void
  categories?: string[]
  initialFilters?: ProductFilters
}

/**
 * Product filters component with search, category, and price filters
 * 
 * @example
 * ```tsx
 * <ProductFilters
 *   onFiltersChange={(filters) => setFilters(filters)}
 *   categories={['Electronics', 'Books', 'Clothing']}
 * />
 * ```
 */
const ProductFilters: React.FC<ProductFiltersProps> = memo(({
  onFiltersChange,
  categories = [],
  initialFilters,
}) => {
  const [searchTerm, setSearchTerm] = useState(initialFilters?.search || '')
  const [selectedCategory, setSelectedCategory] = useState(initialFilters?.category || undefined)
  const [minPrice, setMinPrice] = useState<string>(initialFilters?.minPrice?.toString() || '')
  const [maxPrice, setMaxPrice] = useState<string>(initialFilters?.maxPrice?.toString() || '')
  const [sortBy, setSortBy] = useState<'name' | 'price' | 'createdAt'>(initialFilters?.sortBy || 'name')
  const [sortOrder, setSortOrder] = useState<'asc' | 'desc'>(initialFilters?.sortOrder || 'asc')

  const debouncedSearch = useDebounce(searchTerm, 500)

  const handleFiltersChange = useCallback(() => {
    const filters: ProductFilters = {
      search: debouncedSearch || undefined,
      category: selectedCategory || undefined,
      minPrice: minPrice ? parseFloat(minPrice) : undefined,
      maxPrice: maxPrice ? parseFloat(maxPrice) : undefined,
      sortBy,
      sortOrder,
    }

    // Remove undefined values
    Object.keys(filters).forEach((key) => {
      if (filters[key as keyof ProductFilters] === undefined) {
        delete filters[key as keyof ProductFilters]
      }
    })

    onFiltersChange(filters)
  }, [debouncedSearch, selectedCategory, minPrice, maxPrice, sortBy, sortOrder, onFiltersChange])

  React.useEffect(() => {
    handleFiltersChange()
  }, [handleFiltersChange])

  const handleClear = useCallback(() => {
    setSearchTerm('')
    setSelectedCategory(undefined)
    setMinPrice('')
    setMaxPrice('')
    setSortBy('name')
    setSortOrder('asc')
  }, [])

  return (
    <Card title="Filters" style={{ marginBottom: '1.5rem' }}>
      <Space direction="vertical" style={{ width: '100%' }} size="middle">
        <Search
          placeholder="Search products..."
          prefix={<SearchOutlined />}
          value={searchTerm}
          onChange={(e) => setSearchTerm(e.target.value)}
          allowClear
        />

        {categories.length > 0 && (
          <Select
            placeholder="Select category"
            style={{ width: '100%' }}
            value={selectedCategory}
            onChange={setSelectedCategory}
            allowClear
          >
            {categories.map((category) => (
              <Option key={category} value={category}>
                {category}
              </Option>
            ))}
          </Select>
        )}

        <Space style={{ width: '100%' }}>
          <Input
            type="number"
            placeholder="Min price"
            prefix="$"
            value={minPrice}
            onChange={(e) => setMinPrice(e.target.value)}
            style={{ flex: 1 }}
          />
          <Input
            type="number"
            placeholder="Max price"
            prefix="$"
            value={maxPrice}
            onChange={(e) => setMaxPrice(e.target.value)}
            style={{ flex: 1 }}
          />
        </Space>

        <Space>
          <Select
            value={sortBy}
            onChange={setSortBy}
            style={{ width: 120 }}
          >
            <Option value="name">Name</Option>
            <Option value="price">Price</Option>
            <Option value="createdAt">Date</Option>
          </Select>
          <Select
            value={sortOrder}
            onChange={setSortOrder}
            style={{ width: 100 }}
          >
            <Option value="asc">Ascending</Option>
            <Option value="desc">Descending</Option>
          </Select>
        </Space>

        <Button
          icon={<ClearOutlined />}
          onClick={handleClear}
          style={{ width: '100%' }}
        >
          Clear Filters
        </Button>
      </Space>
    </Card>
  )
})

ProductFilters.displayName = 'ProductFilters'

export default ProductFilters

