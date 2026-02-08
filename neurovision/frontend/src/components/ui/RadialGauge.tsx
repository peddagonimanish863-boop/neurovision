import React from 'react'
import { motion } from 'framer-motion'

interface RadialGaugeProps {
  intent: string
  confidence: number
  size?: number
}

export const RadialGauge = ({ 
  intent, 
  confidence, 
  size = 120 
}: RadialGaugeProps) => {
  const circumference = 2 * Math.PI * (size / 2 - 10)
  const strokeDashoffset = circumference * (1 - Math.max(0, Math.min(1, confidence)))

  const getColor = () => {
    if (confidence > 0.8) return '#00D9FF'
    if (confidence > 0.6) return '#8B5CF6'
    return '#EC4899'
  }

  return (
    <div className="flex flex-col items-center gap-4">
      <svg width={size} height={size} className="transform -rotate-90">
        {/* Background circle */}
        <circle
          cx={size / 2}
          cy={size / 2}
          r={size / 2 - 10}
          fill="none"
          stroke="rgba(255, 255, 255, 0.1)"
          strokeWidth="8"
        />
        {/* Progress circle */}
        <motion.circle
          cx={size / 2}
          cy={size / 2}
          r={size / 2 - 10}
          fill="none"
          stroke={getColor()}
          strokeWidth="8"
          strokeDasharray={circumference}
          initial={{ strokeDashoffset: circumference }}
          animate={{ strokeDashoffset }}
          transition={{ duration: 0.8, ease: 'easeOut' }}
          strokeLinecap="round"
        />
      </svg>
      <div className="text-center">
        <div className="text-sm font-semibold text-blue-200">{intent}</div>
        <motion.div 
          className="text-2xl font-bold text-cyan-glow"
          initial={{ opacity: 0 }}
          animate={{ opacity: 1 }}
        >
          {(confidence * 100).toFixed(0)}%
        </motion.div>
      </div>
    </div>
  )
}
