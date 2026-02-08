import React, { useState, useEffect } from 'react'
import { motion } from 'framer-motion'
import { useNavigate } from 'react-router-dom'
import { GlassCard } from '../components/ui/GlassCard'
import { MagneticButton } from '../components/ui/MagneticButton'
import { TypewriterText } from '../components/ui/TypewriterText'

const NeuralBackground = () => {
  const [particles, setParticles] = useState<Array<{ id: number; x: number; y: number }>>([])

  useEffect(() => {
    const newParticles = Array.from({ length: 50 }, (_, i) => ({
      id: i,
      x: Math.random() * 100,
      y: Math.random() * 100,
    }))
    setParticles(newParticles)
  }, [])

  return (
    <div className="fixed inset-0 overflow-hidden pointer-events-none">
      {particles.map((particle) => (
        <motion.div
          key={particle.id}
          initial={{ opacity: 0 }}
          animate={{ 
            opacity: [0.2, 0.5, 0.2],
            y: [particle.y, particle.y - 100, particle.y],
            x: [particle.x, particle.x + Math.random() * 50 - 25, particle.x]
          }}
          transition={{
            duration: Math.random() * 5 + 5,
            repeat: Infinity,
            ease: 'easeInOut'
          }}
          className="absolute w-1 h-1 bg-cyan-glow rounded-full blur-sm"
          style={{
            left: `${particle.x}%`,
            top: `${particle.y}%`,
          }}
        />
      ))}
    </div>
  )
}

export default function Landing() {
  const navigate = useNavigate()
  const containerVariants = {
    hidden: { opacity: 0 },
    visible: {
      opacity: 1,
      transition: {
        staggerChildren: 0.2,
      },
    },
  }

  const itemVariants = {
    hidden: { opacity: 0, y: 20 },
    visible: {
      opacity: 1,
      y: 0,
      transition: { duration: 0.8 },
    },
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-slate-900 via-navy to-slate-900 overflow-hidden">
      <NeuralBackground />

      {/* Navigation */}
      <motion.nav
        initial={{ opacity: 0, y: -20 }}
        animate={{ opacity: 1, y: 0 }}
        className="relative z-10 flex justify-between items-center px-8 py-6"
      >
        <motion.div className="text-2xl font-bold bg-gradient-to-r from-cyan-glow to-neon-pink bg-clip-text text-transparent">
          🧠 NeuroVision
        </motion.div>
        <div className="flex gap-4">
          <MagneticButton variant="outline">Docs</MagneticButton>
          <MagneticButton onClick={() => navigate('/dashboard')}>Get Started</MagneticButton>
        </div>
      </motion.nav>

      {/* Hero Section */}
      <motion.div
        variants={containerVariants}
        initial="hidden"
        animate="visible"
        className="relative z-10 max-w-6xl mx-auto px-8 py-20 text-center"
      >
        <motion.div variants={itemVariants} className="mb-8">
          <TypewriterText
            text="Brain-Computer Interface Meets Augmented Reality"
            className="text-5xl md:text-6xl font-bold text-white mb-4"
          />
        </motion.div>

        <motion.p
          variants={itemVariants}
          className="text-xl text-blue-200 mb-12 max-w-2xl mx-auto"
        >
          Experience the future of human-computer interaction with real-time EEG processing,
          AI-powered intent classification, and seamless AR visualization.
        </motion.p>

        <motion.div variants={itemVariants} className="flex gap-4 justify-center mb-16">
          <MagneticButton 
            onClick={() => navigate('/dashboard')}
            className="px-10 py-4 text-lg"
          >
            Launch Platform →
          </MagneticButton>
          <MagneticButton 
            variant="outline"
            className="px-10 py-4 text-lg"
          >
            Learn More
          </MagneticButton>
        </motion.div>

        {/* Feature Grid */}
        <motion.div
          variants={containerVariants}
          initial="hidden"
          animate="visible"
          className="grid grid-cols-1 md:grid-cols-3 gap-6 mt-20"
        >
          {[
            { icon: '⚡', title: 'Real-time Processing', desc: '250Hz EEG sampling with <50ms latency' },
            { icon: '🧠', title: 'AI Intent Detection', desc: '10 intents with >85% accuracy' },
            { icon: '🎨', title: 'AR Visualization', desc: 'Immersive 3D neural visualization' },
          ].map((feature, i) => (
            <motion.div key={i} variants={itemVariants}>
              <GlassCard className="h-full">
                <div className="text-4xl mb-4">{feature.icon}</div>
                <h3 className="text-xl font-bold text-white mb-2">{feature.title}</h3>
                <p className="text-blue-200">{feature.desc}</p>
              </GlassCard>
            </motion.div>
          ))}
        </motion.div>

        {/* Stats Section */}
        <motion.div
          variants={containerVariants}
          initial="hidden"
          animate="visible"
          className="grid grid-cols-3 gap-8 mt-20 text-center"
        >
          {[
            { value: '<50ms', label: 'Latency' },
            { value: '>85%', label: 'Accuracy' },
            { value: '8', label: 'EEG Channels' },
          ].map((stat, i) => (
            <motion.div key={i} variants={itemVariants}>
              <motion.div
                className="text-4xl font-bold text-cyan-glow"
                initial={{ scale: 0 }}
                animate={{ scale: 1 }}
                transition={{ delay: 0.5 + i * 0.1, type: 'spring' }}
              >
                {stat.value}
              </motion.div>
              <p className="text-blue-200 mt-2">{stat.label}</p>
            </motion.div>
          ))}
        </motion.div>
      </motion.div>

      {/* CTA Section */}
      <motion.div
        initial={{ opacity: 0 }}
        whileInView={{ opacity: 1 }}
        transition={{ duration: 0.8 }}
        className="relative z-10 mt-32 mb-20 px-8"
      >
        <GlassCard className="max-w-2xl mx-auto text-center py-12">
          <h2 className="text-3xl font-bold text-white mb-4">Ready to explore your mind?</h2>
          <p className="text-blue-200 mb-6">Start your personalized calibration journey</p>
          <MagneticButton 
            onClick={() => navigate('/calibration')}
            className="px-8 py-3"
          >
            Begin Calibration
          </MagneticButton>
        </GlassCard>
      </motion.div>
    </div>
  )
}
