import React, { useCallback } from 'react'
import { Form, Input, Button, Alert, Typography } from 'antd'
import { UserOutlined, LockOutlined, MailOutlined } from '@ant-design/icons'
import { useAuth } from '../hooks/useAuth'
import { isValidEmail, validatePassword, validateRequired } from '@shared/utils/validators'

const { Title } = Typography

interface RegisterFormProps {
  onSuccess?: () => void
  onNavigateToLogin?: () => void
}

/**
 * Registration form component
 * Handles new user registration
 * 
 * @example
 * ```tsx
 * <RegisterForm
 *   onSuccess={() => navigate('/dashboard')}
 *   onNavigateToLogin={() => navigate('/login')}
 * />
 * ```
 */
const RegisterForm: React.FC<RegisterFormProps> = ({
  onSuccess,
  onNavigateToLogin,
}) => {
  const { register, error, isLoading } = useAuth()
  const [form] = Form.useForm()

  const handleSubmit = useCallback(
    async (values: {
      email: string
      password: string
      firstName: string
      lastName: string
    }) => {
      try {
        await register({
          email: values.email,
          password: values.password,
          firstName: values.firstName,
          lastName: values.lastName,
        })
        onSuccess?.()
      } catch (error) {
        // Error is handled by auth context
        console.error('Registration error:', error)
      }
    },
    [register, onSuccess]
  )

  return (
    <div style={{ maxWidth: '400px', margin: '0 auto', padding: '2rem' }}>
      <Title level={2} style={{ textAlign: 'center', marginBottom: '2rem' }}>
        Register
      </Title>

      {error && (
        <Alert
          message="Registration Failed"
          description={error}
          type="error"
          showIcon
          closable
          style={{ marginBottom: '1.5rem' }}
        />
      )}

      <Form
        form={form}
        name="register"
        onFinish={handleSubmit}
        layout="vertical"
        size="large"
        autoComplete="off"
      >
        <Form.Item
          name="firstName"
          label="First Name"
          rules={[
            { required: true, message: 'Please enter your first name' },
            { min: 2, message: 'First name must be at least 2 characters' },
          ]}
        >
          <Input prefix={<UserOutlined />} placeholder="First Name" />
        </Form.Item>

        <Form.Item
          name="lastName"
          label="Last Name"
          rules={[
            { required: true, message: 'Please enter your last name' },
            { min: 2, message: 'Last name must be at least 2 characters' },
          ]}
        >
          <Input prefix={<UserOutlined />} placeholder="Last Name" />
        </Form.Item>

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
            prefix={<MailOutlined />}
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
              validator: (_, value) => {
                if (!value) return Promise.resolve()
                const validation = validatePassword(value, 8)
                if (!validation.isValid) {
                  return Promise.reject(validation.error)
                }
                return Promise.resolve()
              },
            },
          ]}
        >
          <Input.Password
            prefix={<LockOutlined />}
            placeholder="Password"
          />
        </Form.Item>

        <Form.Item
          name="confirmPassword"
          label="Confirm Password"
          dependencies={['password']}
          rules={[
            { required: true, message: 'Please confirm your password' },
            ({ getFieldValue }) => ({
              validator(_, value) {
                if (!value || getFieldValue('password') === value) {
                  return Promise.resolve()
                }
                return Promise.reject('Passwords do not match')
              },
            }),
          ]}
        >
          <Input.Password
            prefix={<LockOutlined />}
            placeholder="Confirm Password"
          />
        </Form.Item>

        <Form.Item>
          <Button
            type="primary"
            htmlType="submit"
            block
            loading={isLoading}
          >
            Register
          </Button>
        </Form.Item>

        {onNavigateToLogin && (
          <Form.Item style={{ textAlign: 'center', marginBottom: 0 }}>
            <Button type="link" onClick={onNavigateToLogin}>
              Already have an account? Login here
            </Button>
          </Form.Item>
        )}
      </Form>
    </div>
  )
}

export default RegisterForm

