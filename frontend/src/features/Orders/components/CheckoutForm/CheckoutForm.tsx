import React, { useCallback, useState } from 'react'
import { Form, Input, Button, Select, Card, Typography, Space } from 'antd'
import { validateRequired, isValidEmail } from '@shared/utils/validators'
import type { ShippingAddress } from '../../types/orders.types'

const { Title } = Typography
const { Option } = Select

interface CheckoutFormProps {
  onSubmit: (data: {
    shippingAddress: ShippingAddress
    paymentMethod: string
  }) => Promise<void>
  loading?: boolean
}

/**
 * Checkout form component
 * Handles shipping address and payment method selection
 * 
 * @example
 * ```tsx
 * <CheckoutForm
 *   onSubmit={handleCheckout}
 *   loading={isSubmitting}
 * />
 * ```
 */
const CheckoutForm: React.FC<CheckoutFormProps> = ({ onSubmit, loading = false }) => {
  const [form] = Form.useForm()

  const handleSubmit = useCallback(
    async (values: any) => {
      const shippingAddress: ShippingAddress = {
        street: values.street,
        city: values.city,
        state: values.state,
        zipCode: values.zipCode,
        country: values.country || 'United States',
      }

      await onSubmit({
        shippingAddress,
        paymentMethod: values.paymentMethod,
      })
    },
    [onSubmit]
  )

  return (
    <Card>
      <Title level={4} style={{ marginBottom: '1.5rem' }}>
        Shipping Information
      </Title>

      <Form
        form={form}
        layout="vertical"
        onFinish={handleSubmit}
        autoComplete="off"
      >
        <Form.Item
          name="street"
          label="Street Address"
          rules={[
            { required: true, message: 'Please enter your street address' },
            { min: 5, message: 'Address must be at least 5 characters' },
          ]}
        >
          <Input placeholder="123 Main St" />
        </Form.Item>

        <Space style={{ width: '100%' }}>
          <Form.Item
            name="city"
            label="City"
            rules={[{ required: true, message: 'Please enter your city' }]}
            style={{ flex: 1 }}
          >
            <Input placeholder="City" />
          </Form.Item>

          <Form.Item
            name="state"
            label="State"
            rules={[{ required: true, message: 'Please select your state' }]}
            style={{ flex: 1 }}
          >
            <Input placeholder="State" />
          </Form.Item>
        </Space>

        <Space style={{ width: '100%' }}>
          <Form.Item
            name="zipCode"
            label="Zip Code"
            rules={[
              { required: true, message: 'Please enter your zip code' },
              { pattern: /^\d{5}(-\d{4})?$/, message: 'Please enter a valid zip code' },
            ]}
            style={{ flex: 1 }}
          >
            <Input placeholder="12345" />
          </Form.Item>

          <Form.Item
            name="country"
            label="Country"
            initialValue="United States"
            style={{ flex: 1 }}
          >
            <Select>
              <Option value="United States">United States</Option>
              <Option value="Canada">Canada</Option>
              <Option value="Mexico">Mexico</Option>
            </Select>
          </Form.Item>
        </Space>

        <Title level={4} style={{ marginTop: '1.5rem', marginBottom: '1rem' }}>
          Payment Method
        </Title>

        <Form.Item
          name="paymentMethod"
          rules={[{ required: true, message: 'Please select a payment method' }]}
        >
          <Select placeholder="Select payment method">
            <Option value="credit_card">Credit Card</Option>
            <Option value="debit_card">Debit Card</Option>
            <Option value="paypal">PayPal</Option>
            <Option value="bank_transfer">Bank Transfer</Option>
          </Select>
        </Form.Item>

        <Form.Item>
          <Button
            type="primary"
            htmlType="submit"
            block
            size="large"
            loading={loading}
          >
            Complete Order
          </Button>
        </Form.Item>
      </Form>
    </Card>
  )
}

export default CheckoutForm

