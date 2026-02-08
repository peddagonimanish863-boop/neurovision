import React from 'react'
import { motion } from 'framer-motion'

interface TypewriterTextProps {
  text: string
  delay?: number
  className?: string
}

export const TypewriterText = ({ 
  text, 
  delay = 0,
  className = ''
}: TypewriterTextProps) => {
  return (
    <motion.div className={className}>
      {text.split('').map((char, index) => (
        <motion.span
          key={index}
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
          transition={{
            duration: 0.05,
            delay: delay + index * 0.05
          }}
        >
          {char}
        </motion.span>
      ))}
    </motion.div>
  )
}
