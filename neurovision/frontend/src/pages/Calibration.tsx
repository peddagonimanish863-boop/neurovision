import React, { useState } from 'react'
import { motion } from 'framer-motion'
import { GlassCard } from '../components/ui/GlassCard'
import { MagneticButton } from '../components/ui/MagneticButton'
import { LoadingAnimation } from '../components/ui/LoadingAnimation'

const intents = ['rest', 'call', 'navigate', 'translate', 'search', 'dismiss']

export default function Calibration() {
  const [currentIntent, setCurrentIntent] = useState(0)
  const [progress, setProgress] = useState(0)
  const [isCalibrating, setIsCalibrating] = useState(false)
  const [completedIntents, setCompletedIntents] = useState<Set<number>>(new Set())

  const startCalibration = () => {
    setIsCalibrating(true)
    // Simulate calibration progress
    const interval = setInterval(() => {
      setProgress((prev) => {
        if (prev >= 100) {
          clearInterval(interval)
          setCompletedIntents(new Set([...completedIntents, currentIntent]))
          setIsCalibrating(false)
          return 0
        }
        return prev + Math.random() * 20
      })
    }, 500)
  }

  const nextIntent = () => {
    if (currentIntent < intents.length - 1) {
      setCurrentIntent(currentIntent + 1)
      setProgress(0)
    }
  }

  const containerVariants = {
    hidden: { opacity: 0 },
    visible: {
      opacity: 1,
      transition: { staggerChildren: 0.1 },
    },
  }

  const itemVariants = {
    hidden: { opacity: 0, y: 20 },
    visible: { opacity: 1, y: 0 },
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-900 via-navy to-slate-900 p-8">
      {/* Header */}
      <motion.div
        initial={{ opacity: 0, y: -20 }}
        animate={{ opacity: 1, y: 0 }}
        className="mb-8 text-center"
      >
        <h1 className="text-4xl font-bold text-white mb-2">Brain Calibration</h1>
        <p className="text-blue-200">Train your personalized intent classifier</p>
      </motion.div>

      <div className="max-w-2xl mx-auto">
        {/* Overall Progress */}
        <motion.div
          variants={itemVariants}
          initial="hidden"
          animate="visible"
          className="mb-12"
        >
          <GlassCard className="p-8">
            <div className="flex justify-between items-center mb-4">
              <h2 className="text-xl font-bold text-white">Overall Progress</h2>
              <span className="text-cyan-glow font-bold text-lg">
                {completedIntents.size} / {intents.length}
              </span>
            </div>
            <div className="w-full bg-white/10 rounded-full h-4 overflow-hidden">
              <motion.div
                className="h-full bg-gradient-to-r from-cyan-glow to-electric-purple"
                initial={{ width: 0 }}
                animate={{ width: `${(completedIntents.size / intents.length) * 100}%` }}
                transition={{ duration: 0.6, ease: 'easeOut' }}
              />
            </div>
          </GlassCard>
        </motion.div>

        {/* Intent Selection */}
        <motion.div
          variants={containerVariants}
          initial="hidden"
          animate="visible"
          className="mb-12"
        >
          <GlassCard className="p-8">
            <h3 className="text-lg font-semibold text-white mb-4">Select Intent</h3>
            <div className="grid grid-cols-2 gap-4">
              {intents.map((intent, i) => (
                <motion.button
                  key={i}
                  variants={itemVariants}
                  onClick={() => {
                    setCurrentIntent(i)
                    setProgress(0)
                  }}
                  className={`p-4 rounded-lg transition-all font-semibold capitalize ${
                    currentIntent === i
                      ? 'bg-cyan-glow text-navy ring-2 ring-electric-purple'
                      : completedIntents.has(i)
                      ? 'bg-electric-purple/30 text-white border border-electric-purple'
                      : 'bg-white/10 text-blue-200 hover:bg-white/20'
                  }`}
                >
                  {intent}
                  {completedIntents.has(i) && ' ✓'}
                </motion.button>
              ))}
            </div>
          </GlassCard>
        </motion.div>

        {/* Calibration Area */}
        <motion.div
          variants={itemVariants}
          initial="hidden"
          animate="visible"
        >
          <GlassCard className="p-12 text-center">
            {isCalibrating ? (
              <div>
                <LoadingAnimation />
                <div className="mt-8">
                  <div className="flex justify-between items-center mb-3">
                    <span className="text-blue-200">Calibrating...</span>
                    <span className="text-cyan-glow font-bold">{Math.round(progress)}%</span>
                  </div>
                  <div className="w-full bg-white/10 rounded-full h-4 overflow-hidden">
                    <motion.div
                      className="h-full bg-gradient-to-r from-cyan-glow to-electric-purple"
                      initial={{ width: 0 }}
                      animate={{ width: `${progress}%` }}
                      transition={{ duration: 0.3 }}
                    />
                  </div>
                </div>
              </div>
            ) : (
              <div>
                <div className="text-6xl mb-4">🧠</div>
                <h3 className="text-2xl font-bold text-white mb-4 capitalize">
                  {intents[currentIntent]} Intent
                </h3>
                <p className="text-blue-200 mb-8">
                  Focus on the '{intents[currentIntent]}' intent and click start when ready
                </p>
                <div className="flex gap-4 justify-center">
                  <MagneticButton
                    onClick={startCalibration}
                    className="px-8 py-3"
                  >
                    Start Calibration
                  </MagneticButton>
                  <MagneticButton
                    onClick={nextIntent}
                    variant="outline"
                    className="px-8 py-3"
                  >
                    Skip
                  </MagneticButton>
                </div>
              </div>
            )}
          </GlassCard>
        </motion.div>

        {/* Info */}
        <motion.div
          variants={itemVariants}
          initial="hidden"
          animate="visible"
          className="mt-8"
        >
          <GlassCard className="p-6">
            <h4 className="font-semibold text-white mb-3">💡 Tips for Best Results</h4>
            <ul className="space-y-2 text-blue-200 text-sm">
              <li>• Keep your eyes focused on the screen</li>
              <li>• Minimize head movements</li>
              <li>• Complete all intents for better accuracy</li>
              <li>• Allow at least 30 seconds per intent</li>
            </ul>
          </GlassCard>
        </motion.div>
      </div>
    </div>
  )
}
