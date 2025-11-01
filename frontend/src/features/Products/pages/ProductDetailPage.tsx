import React from 'react'
import { useParams, useNavigate } from 'react-router-dom'
import { Button, Card, Descriptions, Image, Typography, Space, Tag, Spin } from 'antd'
import { ArrowLeftOutlined, ShoppingCartOutlined } from '@ant-design/icons'
import { useProduct } from '../hooks/useProduct'
import { formatCurrency, formatDate } from '@shared/utils/formatters'
import LoadingSpinner from '@shared/components/LoadingSpinner'

const { Title, Paragraph } = Typography

/**
 * Product detail page - displays full product information
 * 
 * @example
 * ```tsx
 * <Route path="/products/:id" element={<ProductDetailPage />} />
 * ```
 */
const ProductDetailPage: React.FC = () => {
  const { id } = useParams<{ id: string }>()
  const navigate = useNavigate()
  const productId = id ? parseInt(id, 10) : null

  const { product, loading, error } = useProduct(productId, {
    immediate: true,
  })

  const handleBack = () => {
    navigate(-1)
  }

  const handleAddToCart = () => {
    // Will be implemented when Cart feature is ready
    if (product) {
      console.log('Add to cart:', product.id)
    }
  }

  if (loading) {
    return <LoadingSpinner fullScreen tip="Loading product..." />
  }

  if (error || !product) {
    return (
      <div style={{ padding: '2rem', textAlign: 'center' }}>
        <Title level={3}>Product not found</Title>
        <Paragraph>{error?.message || 'The product you are looking for does not exist.'}</Paragraph>
        <Button onClick={handleBack}>Go Back</Button>
      </div>
    )
  }

  const isOutOfStock = product.stock === 0

  return (
    <div style={{ padding: '2rem', maxWidth: '1200px', margin: '0 auto' }}>
      <Button
        icon={<ArrowLeftOutlined />}
        onClick={handleBack}
        style={{ marginBottom: '1.5rem' }}
      >
        Back to Products
      </Button>

      <Card>
        <Space direction="vertical" size="large" style={{ width: '100%' }}>
          <div style={{ display: 'flex', gap: '2rem', flexWrap: 'wrap' }}>
            <div style={{ flex: '0 0 400px' }}>
              {product.imageUrl ? (
                <Image
                  src={product.imageUrl}
                  alt={product.name}
                  style={{ width: '100%', borderRadius: '8px' }}
                  preview
                />
              ) : (
                <div
                  style={{
                    width: '100%',
                    height: '400px',
                    display: 'flex',
                    alignItems: 'center',
                    justifyContent: 'center',
                    background: '#f0f0f0',
                    borderRadius: '8px',
                    color: '#999',
                  }}
                >
                  No Image Available
                </div>
              )}
            </div>

            <div style={{ flex: '1 1 400px' }}>
              <Space direction="vertical" size="middle" style={{ width: '100%' }}>
                <div>
                  <Tag color="blue">{product.category}</Tag>
                  {product.isActive !== false && product.stock > 0 && (
                    <Tag color="green">{product.stock} in stock</Tag>
                  )}
                  {isOutOfStock && <Tag color="red">Out of Stock</Tag>}
                  {product.isActive === false && <Tag color="default">Inactive</Tag>}
                </div>

                <Title level={2}>{product.name}</Title>

                <div style={{ fontSize: '2rem', fontWeight: 'bold', color: '#1890ff' }}>
                  {formatCurrency(product.price)}
                </div>

                {product.description && (
                  <Paragraph style={{ fontSize: '1.1rem', lineHeight: 1.6 }}>
                    {product.description}
                  </Paragraph>
                )}

                <Space>
                  <Button
                    type="primary"
                    size="large"
                    icon={<ShoppingCartOutlined />}
                    onClick={handleAddToCart}
                    disabled={isOutOfStock}
                  >
                    {isOutOfStock ? 'Out of Stock' : 'Add to Cart'}
                  </Button>
                </Space>
              </Space>
            </div>
          </div>

          <Descriptions title="Product Details" bordered column={2}>
            <Descriptions.Item label="Category">{product.category}</Descriptions.Item>
            <Descriptions.Item label="Stock">
              {product.stock} {product.stock === 1 ? 'item' : 'items'}
            </Descriptions.Item>
            <Descriptions.Item label="Price">{formatCurrency(product.price)}</Descriptions.Item>
            <Descriptions.Item label="Status">
              {isOutOfStock ? 'Out of Stock' : product.isActive === false ? 'Inactive' : 'Available'}
            </Descriptions.Item>
            {product.createdAt && (
              <Descriptions.Item label="Created">
                {formatDate(product.createdAt)}
              </Descriptions.Item>
            )}
            {product.updatedAt && (
              <Descriptions.Item label="Last Updated">
                {formatDate(product.updatedAt)}
              </Descriptions.Item>
            )}
          </Descriptions>
        </Space>
      </Card>
    </div>
  )
}

export default ProductDetailPage

