import React, { useState, useEffect } from 'react'
import { motion } from 'framer-motion'

interface EEGVisualizerProps {
  data: number[][]
  isLive?: boolean
}

export const EEGVisualizer = ({ data, isLive = false }: EEGVisualizerProps) => {
  const [displayData, setDisplayData] = useState<number[][]>(data)

  useEffect(() => {
    if (isLive) {
      setDisplayData(data)
    }
  }, [data, isLive])

  const channels = 8
  const height = 300
  const channelHeight = height / channels
  const width = 800

  return (
    <motion.div
      initial={{ opacity: 0 }}
      animate={{ opacity: 1 }}
      className="w-full bg-gradient-to-b from-navy/50 to-electric-purple/20 rounded-lg p-4 overflow-hidden"
    >
      <svg width={width} height={height} className="w-full">
        {displayData.map((channelData, chIndex) => {
          const yOffset = chIndex * channelHeight + channelHeight / 2
          const points = channelData
            .map((value, idx) => {
              const x = (idx / channelData.length) * width
              const y = yOffset - (value / 100) * (channelHeight / 2)
              return `${x},${y}`
            })
            .join(' ')

          return (
            <g key={chIndex}>
              {/* Channel line */}
              <polyline
                points={points}
                fill="none"
                stroke="#00D9FF"
                strokeWidth="2"
                opacity="0.8"
              />
              {/* Channel label */}
              <text
                x="10"
                y={yOffset + 5}
                fill="#CADCFC"
                fontSize="12"
                fontWeight="bold"
              >
                Ch {chIndex + 1}
              </text>
              {/* Grid line */}
              <line
                x1="0"
                y1={yOffset}
                x2={width}
                y2={yOffset}
                stroke="rgba(255, 255, 255, 0.05)"
                strokeWidth="1"
              />
            </g>
          )
        })}
      </svg>
      {isLive && (
        <motion.div
          animate={{ scale: [1, 1.2, 1] }}
          transition={{ duration: 1, repeat: Infinity }}
          className="mt-2 flex items-center gap-2"
        >
          <div className="w-2 h-2 bg-cyan-glow rounded-full" />
          <span className="text-xs text-cyan-glow">Live streaming</span>
        </motion.div>
      )}
    </motion.div>
  )
}
