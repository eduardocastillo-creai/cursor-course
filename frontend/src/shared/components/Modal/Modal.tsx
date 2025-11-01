import React, { createContext, useContext, ReactNode } from 'react'
import { Modal as AntModal } from 'antd'

interface ModalContextValue {
  close: () => void
}

const ModalContext = createContext<ModalContextValue | null>(null)

export const useModalContext = (): ModalContextValue => {
  const context = useContext(ModalContext)
  if (!context) {
    throw new Error('Modal components must be used within Modal')
  }
  return context
}

interface ModalProps {
  isOpen: boolean
  onClose: () => void
  title?: string
  children: ReactNode
  footer?: ReactNode
  width?: number | string
  centered?: boolean
  closable?: boolean
  maskClosable?: boolean
}

interface ModalComponent extends React.FC<ModalProps> {
  Header: React.FC<{ children: ReactNode }>
  Body: React.FC<{ children: ReactNode }>
  Footer: React.FC<{ children: ReactNode }>
}

/**
 * Compound Modal component with Header, Body, and Footer sub-components
 * 
 * @example
 * ```tsx
 * <Modal isOpen={isOpen} onClose={close}>
 *   <Modal.Header>Confirm Action</Modal.Header>
 *   <Modal.Body>Are you sure you want to proceed?</Modal.Body>
 *   <Modal.Footer>
 *     <Button onClick={close}>Cancel</Button>
 *     <Button type="primary" onClick={handleConfirm}>Confirm</Button>
 *   </Modal.Footer>
 * </Modal>
 * ```
 */
const Modal: ModalComponent = ({
  isOpen,
  onClose,
  title,
  children,
  footer,
  width,
  centered = true,
  closable = true,
  maskClosable = true,
}) => {
  if (!isOpen) return null

  const contextValue: ModalContextValue = {
    close: onClose,
  }

  return (
    <ModalContext.Provider value={contextValue}>
      <AntModal
        open={isOpen}
        onCancel={onClose}
        title={title}
        footer={footer}
        width={width}
        centered={centered}
        closable={closable}
        maskClosable={maskClosable}
      >
        {children}
      </AntModal>
    </ModalContext.Provider>
  )
}

Modal.Header = ({ children }) => {
  const { close } = useModalContext()
  return (
    <div style={{ display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: '1rem' }}>
      <h2 style={{ margin: 0 }}>{children}</h2>
      <button
        onClick={close}
        style={{
          background: 'none',
          border: 'none',
          fontSize: '1.5rem',
          cursor: 'pointer',
          padding: 0,
          lineHeight: 1,
        }}
        aria-label="Close modal"
      >
        ×
      </button>
    </div>
  )
}

Modal.Body = ({ children }) => {
  return <div>{children}</div>
}

Modal.Footer = ({ children }) => {
  return (
    <div style={{ display: 'flex', justifyContent: 'flex-end', gap: '0.5rem', marginTop: '1.5rem' }}>
      {children}
    </div>
  )
}

export default Modal

