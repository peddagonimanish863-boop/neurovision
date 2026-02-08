import React, { useEffect, useRef } from 'react'
import { motion } from 'framer-motion'

interface MagneticButtonProps {
  children: React.ReactNode
  onClick?: () => void
  className?: string
  variant?: 'primary' | 'secondary' | 'outline'
}

export const MagneticButton = ({ 
  children, 
  onClick, 
  className = '',
  variant = 'primary'
}: MagneticButtonProps) => {
  const ref = useRef<HTMLButtonElement>(null)
  const [position, setPosition] = React.useState({ x: 0, y: 0 })

  const handleMouseMove = (e: React.MouseEvent<HTMLButtonElement>) => {
    if (!ref.current) return
    
    const rect = ref.current.getBoundingClientRect()
    const x = e.clientX - rect.left - rect.width / 2
    const y = e.clientY - rect.top - rect.height / 2
    
    setPosition({ x: x * 0.2, y: y * 0.2 })
  }

  const handleMouseLeave = () => {
    setPosition({ x: 0, y: 0 })
  }

  const variants = {
    primary: 'bg-gradient-to-r from-cyan-glow to-electric-purple text-white hover:shadow-lg hover:shadow-cyan-glow/50',
    secondary: 'bg-electric-purple text-white hover:shadow-lg hover:shadow-purple-500/50',
    outline: 'border-2 border-cyan-glow text-cyan-glow hover:bg-cyan-glow/10'
  }

  return (
    <motion.button
      ref={ref}
      onMouseMove={handleMouseMove}
      onMouseLeave={handleMouseLeave}
      animate={{ x: position.x, y: position.y }}
      transition={{ type: 'spring', stiffness: 150, damping: 15 }}
      onClick={onClick}
      className={`
        px-8 py-3 rounded-lg font-semibold transition-all duration-300
        ${variants[variant]}
        ${className}
      `}
    >
      {children}
    </motion.button>
  )
}
