import React, { useState } from 'react'
import { motion } from 'framer-motion'
import { GlassCard } from '../components/ui/GlassCard'
import { Line, Bar, Doughnut } from 'react-chartjs-2'
import {
  Chart as ChartJS,
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  BarElement,
  Title,
  Tooltip,
  Legend,
  ArcElement,
} from 'chart.js'

ChartJS.register(
  CategoryScale,
  LinearScale,
  PointElement,
  LineElement,
  BarElement,
  ArcElement,
  Title,
  Tooltip,
  Legend
)

export default function Analytics() {
  const [timeRange, setTimeRange] = useState('7d')

  const accuracyChartData = {
    labels: ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'],
    datasets: [
      {
        label: 'Intent Accuracy',
        data: [78, 82, 85, 88, 90, 92, 94],
        borderColor: '#00D9FF',
        backgroundColor: 'rgba(0, 217, 255, 0.1)',
        tension: 0.4,
        fill: true,
      },
    ],
  }

  const intentDistributionData = {
    labels: ['Rest', 'Call', 'Navigate', 'Translate', 'Search', 'Dismiss'],
    datasets: [
      {
        data: [25, 18, 22, 15, 12, 8],
        backgroundColor: ['#00D9FF', '#8B5CF6', '#EC4899', '#00C853', '#FFA726', '#42A5F5'],
      },
    ],
  }

  const sessionData = {
    labels: ['Mon', 'Tue', 'Wed', 'Thu', 'Fri', 'Sat', 'Sun'],
    datasets: [
      {
        label: 'Daily Sessions',
        data: [8, 10, 7, 12, 9, 6, 11],
        backgroundColor: 'rgba(139, 92, 246, 0.8)',
      },
    ],
  }

  const chartOptions = {
    responsive: true,
    maintainAspectRatio: false,
    plugins: {
      legend: {
        labels: { color: '#CADCFC' },
      },
    },
    scales: {
      y: {
        ticks: { color: '#CADCFC' },
        grid: { color: 'rgba(255, 255, 255, 0.1)' },
      },
      x: {
        ticks: { color: '#CADCFC' },
        grid: { color: 'rgba(255, 255, 255, 0.1)' },
      },
    },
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
        <h1 className="text-4xl font-bold text-white mb-2">Analytics</h1>
        <p className="text-blue-200">Track your progress and performance</p>

        {/* Time Range */}
        <div className="mt-4 flex gap-2">
          {['7d', '30d', '90d'].map((range) => (
            <button
              key={range}
              onClick={() => setTimeRange(range)}
              className={`px-4 py-2 rounded-lg transition-colors ${
                timeRange === range
                  ? 'bg-cyan-glow text-navy'
                  : 'bg-white/10 text-blue-200 hover:bg-white/20'
              }`}
            >
              {range === '7d' ? '7 Days' : range === '30d' ? '30 Days' : '90 Days'}
            </button>
          ))}
        </div>
      </motion.div>

      {/* Stats */}
      <motion.div
        variants={containerVariants}
        initial="hidden"
        animate="visible"
        className="grid grid-cols-1 md:grid-cols-3 gap-6 mb-8"
      >
        {[
          { icon: '🎯', label: 'Avg Accuracy', value: '87.5%', trend: '+5.2%' },
          { icon: '⚡', label: 'Total Intents', value: '524', trend: '+12.5%' },
          { icon: '🧠', label: 'Calibrations', value: '12', trend: 'Latest' },
        ].map((stat, i) => (
          <motion.div key={i} variants={itemVariants}>
            <GlassCard className="p-6">
              <div className="flex items-start justify-between">
                <div>
                  <p className="text-sm text-blue-200">{stat.label}</p>
                  <p className="text-3xl font-bold text-cyan-glow mt-2">{stat.value}</p>
                </div>
                <div>
                  <span className="text-2xl">{stat.icon}</span>
                  <p className="text-xs text-green-400 mt-2">{stat.trend}</p>
                </div>
              </div>
            </GlassCard>
          </motion.div>
        ))}
      </motion.div>

      {/* Charts */}
      <motion.div
        variants={containerVariants}
        initial="hidden"
        animate="visible"
        className="grid grid-cols-1 lg:grid-cols-2 gap-6 mb-8"
      >
        {/* Accuracy Trend */}
        <motion.div variants={itemVariants}>
          <GlassCard className="p-6">
            <h3 className="text-xl font-bold text-white mb-4">Accuracy Trend</h3>
            <div className="h-64">
              <Line data={accuracyChartData} options={chartOptions} />
            </div>
          </GlassCard>
        </motion.div>

        {/* Intent Distribution */}
        <motion.div variants={itemVariants}>
          <GlassCard className="p-6">
            <h3 className="text-xl font-bold text-white mb-4">Intent Distribution</h3>
            <div className="h-64">
              <Doughnut data={intentDistributionData} options={chartOptions} />
            </div>
          </GlassCard>
        </motion.div>

        {/* Daily Sessions */}
        <motion.div variants={itemVariants} className="lg:col-span-2">
          <GlassCard className="p-6">
            <h3 className="text-xl font-bold text-white mb-4">Daily Activity</h3>
            <div className="h-64">
              <Bar data={sessionData} options={chartOptions} />
            </div>
          </GlassCard>
        </motion.div>
      </motion.div>

      {/* Recent Sessions Table */}
      <motion.div variants={itemVariants} initial="hidden" animate="visible">
        <GlassCard className="p-6">
          <h3 className="text-xl font-bold text-white mb-4">Recent Sessions</h3>
          <div className="overflow-x-auto">
            <table className="w-full">
              <thead>
                <tr className="border-b border-white/10">
                  <th className="text-left py-3 px-4 text-blue-200">Date</th>
                  <th className="text-left py-3 px-4 text-blue-200">Duration</th>
                  <th className="text-left py-3 px-4 text-blue-200">Intents</th>
                  <th className="text-left py-3 px-4 text-blue-200">Quality</th>
                  <th className="text-left py-3 px-4 text-blue-200">Accuracy</th>
                </tr>
              </thead>
              <tbody>
                {[
                  { date: 'Today', duration: '45 min', intents: 128, quality: 0.95, accuracy: 0.92 },
                  { date: 'Yesterday', duration: '38 min', intents: 112, quality: 0.88, accuracy: 0.89 },
                  { date: '2 days ago', duration: '52 min', intents: 145, quality: 0.92, accuracy: 0.85 },
                  { date: '3 days ago', duration: '41 min', intents: 98, quality: 0.86, accuracy: 0.82 },
                ].map((session, i) => (
                  <motion.tr
                    key={i}
                    initial={{ opacity: 0, x: -20 }}
                    animate={{ opacity: 1, x: 0 }}
                    transition={{ delay: i * 0.05 }}
                    className="border-b border-white/5 hover:bg-white/5 transition-colors"
                  >
                    <td className="py-3 px-4 text-white">{session.date}</td>
                    <td className="py-3 px-4 text-blue-200">{session.duration}</td>
                    <td className="py-3 px-4 text-blue-200">{session.intents}</td>
                    <td className="py-3 px-4">
                      <div className="flex items-center gap-2">
                        <div className="w-2 h-2 bg-green-500 rounded-full" />
                        <span className="text-white">{(session.quality * 100).toFixed(0)}%</span>
                      </div>
                    </td>
                    <td className="py-3 px-4">
                      <span className="px-3 py-1 rounded-full bg-cyan-glow/20 text-cyan-glow text-sm font-semibold">
                        {(session.accuracy * 100).toFixed(1)}%
                      </span>
                    </td>
                  </motion.tr>
                ))}
              </tbody>
            </table>
          </div>
        </GlassCard>
      </motion.div>
    </div>
  )
}
