import React from 'react'
import { motion } from 'framer-motion'

interface GlassCardProps {
  children: React.ReactNode
  className?: string
  onClick?: () => void
  hover?: boolean
}

export const GlassCard = ({ 
  children, 
  className = '', 
  onClick,
  hover = true 
}: GlassCardProps) => {
  return (
    <motion.div
      initial={{ opacity: 0, y: 20 }}
      animate={{ opacity: 1, y: 0 }}
      transition={{ duration: 0.5 }}
      whileHover={hover ? { y: -4 } : {}}
      onClick={onClick}
      className={`glass rounded-2xl p-6 transition-all duration-300 ${
        hover ? 'cursor-pointer hover:shadow-lg hover:border-cyan-glow/50' : ''
      } ${className}`}
    >
      {children}
    </motion.div>
  )
}
