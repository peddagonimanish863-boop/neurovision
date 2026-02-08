import React, { useState } from 'react'
import { motion } from 'framer-motion'
import { GlassCard } from '../components/ui/GlassCard'
import { MagneticButton } from '../components/ui/MagneticButton'
import { RadialGauge } from '../components/ui/RadialGauge'
import { EEGVisualizer } from '../components/dashboard/EEGVisualizer'
import { LoadingAnimation } from '../components/ui/LoadingAnimation'

// Mock EEG data generator
const generateMockEEG = () => {
  return Array.from({ length: 8 }, () =>
    Array.from({ length: 250 }, () => Math.random() * 60 - 30)
  )
}

export default function Dashboard() {
  const [isStreaming, setIsStreaming] = useState(false)
  const [eegData, setEegData] = useState(generateMockEEG())
  const [predictions, setPredictions] = useState([
    { intent: 'Rest', confidence: 0.92 },
    { intent: 'Navigate', confidence: 0.65 },
    { intent: 'Call', confidence: 0.45 },
  ])
  const [status, setStatus] = useState('ready')

  const startStreaming = () => {
    setIsStreaming(true)
    setStatus('streaming')
    const interval = setInterval(() => {
      setEegData(generateMockEEG())
    }, 100)
    return () => clearInterval(interval)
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
        className="mb-8"
      >
        <h1 className="text-4xl font-bold text-white mb-2">Live Dashboard</h1>
        <p className="text-blue-200">Real-time EEG monitoring and intent classification</p>
      </motion.div>

      {/* Status Card */}
      <motion.div
        variants={containerVariants}
        initial="hidden"
        animate="visible"
        className="grid grid-cols-1 md:grid-cols-4 gap-4 mb-8"
      >
        {[
          { label: 'Status', value: status, icon: '⚡' },
          { label: 'Signal Quality', value: '0.95', icon: '📊' },
          { label: 'Latency', value: '45ms', icon: '⏱️' },
          { label: 'FPS', value: '60', icon: '🎬' },
        ].map((stat, i) => (
          <motion.div key={i} variants={itemVariants}>
            <GlassCard>
              <div className="flex items-start justify-between">
                <div>
                  <p className="text-sm text-blue-200">{stat.label}</p>
                  <p className="text-2xl font-bold text-cyan-glow mt-2">{stat.value}</p>
                </div>
                <span className="text-2xl">{stat.icon}</span>
              </div>
            </GlassCard>
          </motion.div>
        ))}
      </motion.div>

      {/* Main Content */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-8">
        {/* EEG Visualization */}
        <motion.div
          variants={itemVariants}
          initial="hidden"
          animate="visible"
          className="lg:col-span-2"
        >
          <GlassCard className="p-6">
            <div className="flex justify-between items-center mb-4">
              <h2 className="text-xl font-bold text-white">EEG Signals</h2>
              <MagneticButton
                onClick={startStreaming}
                variant={isStreaming ? 'secondary' : 'primary'}
                className="px-4 py-2 text-sm"
              >
                {isStreaming ? 'Stop' : 'Start'} Stream
              </MagneticButton>
            </div>
            <EEGVisualizer data={eegData} isLive={isStreaming} />
          </GlassCard>
        </motion.div>

        {/* Intent Prediction */}
        <motion.div variants={itemVariants} initial="hidden" animate="visible">
          <GlassCard className="p-6 h-full">
            <h2 className="text-xl font-bold text-white mb-6">Intent Detection</h2>
            <div className="space-y-6">
              {predictions.map((pred, i) => (
                <div key={i} className="flex justify-center">
                  <RadialGauge
                    intent={pred.intent}
                    confidence={pred.confidence}
                    size={100}
                  />
                </div>
              ))}
            </div>
          </GlassCard>
        </motion.div>
      </div>

      {/* Action Log */}
      <motion.div
        variants={itemVariants}
        initial="hidden"
        animate="visible"
        className="mt-8"
      >
        <GlassCard className="p-6">
          <h2 className="text-xl font-bold text-white mb-4">Recent Actions</h2>
          <div className="space-y-3 max-h-64 overflow-y-auto">
            {[
              { time: '14:32:45', intent: 'Navigate', confidence: 0.92, action: 'Executed' },
              { time: '14:32:40', intent: 'Call', confidence: 0.78, action: 'Confirmed' },
              { time: '14:32:35', intent: 'Rest', confidence: 0.85, action: 'Logged' },
              { time: '14:32:30', intent: 'Translate', confidence: 0.65, action: 'Confirmed' },
            ].map((log, i) => (
              <motion.div
                key={i}
                initial={{ opacity: 0, x: -20 }}
                animate={{ opacity: 1, x: 0 }}
                transition={{ delay: i * 0.05 }}
                className="flex justify-between items-center p-3 bg-white/5 rounded-lg border border-white/10"
              >
                <div>
                  <p className="text-sm text-blue-200">{log.time}</p>
                  <p className="font-semibold text-white">{log.intent}</p>
                </div>
                <div className="text-right">
                  <p className="text-cyan-glow font-bold">{(log.confidence * 100).toFixed(0)}%</p>
                  <p className="text-xs text-blue-300">{log.action}</p>
                </div>
              </motion.div>
            ))}
          </div>
        </GlassCard>
      </motion.div>
    </div>
  )
}
