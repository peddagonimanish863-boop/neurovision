import React from 'react'
import { motion } from 'framer-motion'

export const LoadingAnimation = () => {
  const variants = {
    container: {
      hidden: { opacity: 0 },
      visible: {
        opacity: 1,
        transition: {
          staggerChildren: 0.2,
        },
      },
    },
    item: {
      hidden: { y: 20, opacity: 0 },
      visible: {
        y: 0,
        opacity: 1,
        transition: {
          duration: 0.5,
        },
      },
    },
    dot: {
      hidden: { y: 0 },
      visible: (i: number) => ({
        y: [0, -10, 0],
        transition: {
          duration: 1.4,
          repeat: Infinity,
          delay: i * 0.2,
        },
      }),
    },
  }

  return (
    <motion.div
      variants={variants.container}
      initial="hidden"
      animate="visible"
      className="flex flex-col items-center justify-center gap-8"
    >
      {/* Brain scan animation */}
      <motion.div className="relative w-32 h-32">
        <motion.div
          className="absolute inset-0 border-2 border-transparent border-t-cyan-glow border-r-cyan-glow rounded-full"
          animate={{ rotate: 360 }}
          transition={{ duration: 2, repeat: Infinity, ease: 'linear' }}
        />
        <motion.div
          className="absolute inset-2 border-2 border-transparent border-b-electric-purple border-l-electric-purple rounded-full"
          animate={{ rotate: -360 }}
          transition={{ duration: 3, repeat: Infinity, ease: 'linear' }}
        />
        <div className="absolute inset-0 flex items-center justify-center">
          <div className="w-12 h-12 bg-gradient-to-br from-cyan-glow to-electric-purple rounded-lg opacity-50" />
        </div>
      </motion.div>

      {/* Dots animation */}
      <motion.div className="flex gap-3">
        {[0, 1, 2].map((i) => (
          <motion.div
            key={i}
            variants={variants.dot}
            initial="hidden"
            animate="visible"
            custom={i}
            className="w-3 h-3 bg-cyan-glow rounded-full"
          />
        ))}
      </motion.div>

      <motion.p
        variants={variants.item}
        className="text-blue-200 text-center"
      >
        Processing neural patterns...
      </motion.p>
    </motion.div>
  )
}
