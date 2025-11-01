import React, { useState, useCallback } from 'react'
import { Form, Input, Button, Checkbox, Alert, Typography } from 'antd'
import { UserOutlined, LockOutlined } from '@ant-design/icons'
import { useAuth } from '../hooks/useAuth'
import { isValidEmail, validateRequired } from '@shared/utils/validators'

const { Title } = Typography

interface LoginFormProps {
  onSuccess?: () => void
  onNavigateToRegister?: () => void
}

/**
 * Login form component
 * Handles user authentication
 * 
 * @example
 * ```tsx
 * <LoginForm
 *   onSuccess={() => navigate('/dashboard')}
 *   onNavigateToRegister={() => navigate('/register')}
 * />
 * ```
 */
const LoginForm: React.FC<LoginFormProps> = ({
  onSuccess,
  onNavigateToRegister,
}) => {
  const { login, error, isLoading } = useAuth()
  const [form] = Form.useForm()

  const handleSubmit = useCallback(
    async (values: { email: string; password: string; rememberMe?: boolean }) => {
      try {
        await login({
          email: values.email,
          password: values.password,
          rememberMe: values.rememberMe,
        })
        onSuccess?.()
      } catch (error) {
        // Error is handled by auth context
        console.error('Login error:', error)
      }
    },
    [login, onSuccess]
  )

  return (
    <div style={{ maxWidth: '400px', margin: '0 auto', padding: '2rem' }}>
      <Title level={2} style={{ textAlign: 'center', marginBottom: '2rem' }}>
        Login
      </Title>

      {error && (
        <Alert
          message="Login Failed"
          description={error}
          type="error"
          showIcon
          closable
          style={{ marginBottom: '1.5rem' }}
        />
      )}

      <Form
        form={form}
        name="login"
        onFinish={handleSubmit}
        layout="vertical"
        size="large"
        autoComplete="off"
      >
        <Form.Item
          name="email"
          label="Email"
          rules={[
            { required: true, message: 'Please enter your email' },
            {
              validator: (_, value) => {
                if (!value) return Promise.resolve()
                if (!isValidEmail(value)) {
                  return Promise.reject('Please enter a valid email address')
                }
                return Promise.resolve()
              },
            },
          ]}
        >
          <Input
            prefix={<UserOutlined />}
            placeholder="Email"
            type="email"
          />
        </Form.Item>

        <Form.Item
          name="password"
          label="Password"
          rules={[
            { required: true, message: 'Please enter your password' },
            {
              min: 6,
              message: 'Password must be at least 6 characters',
            },
          ]}
        >
          <Input.Password
            prefix={<LockOutlined />}
            placeholder="Password"
          />
        </Form.Item>

        <Form.Item name="rememberMe" valuePropName="checked">
          <Checkbox>Remember me</Checkbox>
        </Form.Item>

        <Form.Item>
          <Button
            type="primary"
            htmlType="submit"
            block
            loading={isLoading}
          >
            Login
          </Button>
        </Form.Item>

        {onNavigateToRegister && (
          <Form.Item style={{ textAlign: 'center', marginBottom: 0 }}>
            <Button type="link" onClick={onNavigateToRegister}>
              Don't have an account? Register here
            </Button>
          </Form.Item>
        )}
      </Form>
    </div>
  )
}

export default LoginForm

