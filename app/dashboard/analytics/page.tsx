'use client'

import { useEffect, useState } from 'react'
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, LineChart, Line, PieChart, Pie, Cell } from 'recharts'
import { TrendingUp, TrendingDown, Target, Activity } from 'lucide-react'

// Mock analytics data (kept as placeholder)
const performanceData = [
  { month: 'Jan', pnl: 1200, trades: 45 },
  { month: 'Feb', pnl: 2100, trades: 52 },
  { month: 'Mar', pnl: 1800, trades: 48 },
  { month: 'Apr', pnl: 2500, trades: 55 },
  { month: 'May', pnl: 3200, trades: 62 },
  { month: 'Jun', pnl: 2800, trades: 58 },
]

const strategyData = [
  { name: 'LSTM-v2.1', trades: 120, winRate: 65, sharpeRatio: 1.85 },
  { name: 'XGBoost-v1.5', trades: 95, winRate: 58, sharpeRatio: 1.42 },
  { name: 'LSTM-v2.0', trades: 32, winRate: 52, sharpeRatio: 0.98 },
]

const winLossData = [
  { name: 'Wins', value: 145, color: '#26a69a' },
  { name: 'Losses', value: 102, color: '#ef5350' },
]

const COLORS = ['#26a69a', '#2962ff', '#ffb800']

type EquityPoint = {
  date: string
  portfolio_eq: number
  qqq_eq: number
}

type UnsupervisedPoint = {
  date: string
  strategy_eq: number
  spy_eq: number
}

export default function AnalyticsPage() {
  const [equityCurve, setEquityCurve] = useState<EquityPoint[]>([])
  const [unsupCurve, setUnsupCurve] = useState<UnsupervisedPoint[]>([])

  // Fetch real portfolio vs QQQ data from backend API (with fallback to static JSON)
  useEffect(() => {
    const loadData = async () => {
      try {
        const { getEquityCurve } = await import('@/lib/api')
        const data = await getEquityCurve(1)
        
        // Ensure data is properly formatted
        if (Array.isArray(data) && data.length > 0) {
          // Format dates and ensure numeric values
          const formatted = data.map((point: any) => ({
            date: point.date || point.Date || '',
            portfolio_eq: typeof point.portfolio_eq === 'number' ? point.portfolio_eq : parseFloat(point.portfolio_eq) || 0,
            qqq_eq: typeof point.qqq_eq === 'number' ? point.qqq_eq : parseFloat(point.qqq_eq) || 0
          })).filter((point: any) => point.date && !isNaN(point.portfolio_eq) && !isNaN(point.qqq_eq))
          
          setEquityCurve(formatted)
          console.log('Loaded equity curve:', formatted.length, 'points')
        } else {
          console.warn('No equity curve data received')
          setEquityCurve([])
        }
      } catch (err) {
        console.error('Failed to load equity curve', err)
        setEquityCurve([])
      }
    }
    
    loadData()
  }, [])

  // Optional: fetch unsupervised vs SPY equity curve from backend API (with fallback)
  useEffect(() => {
    import('@/lib/api').then(({ getUnsupervisedCurve }) => {
      getUnsupervisedCurve()
        .then((data) => setUnsupCurve(data || []))
        .catch((err) => console.error('Failed to load unsupervised curve', err))
    })
  }, [])

  const totalTrades = 247
  const winRate = (145 / totalTrades) * 100
  const avgSharpeRatio = 1.42
  const maxDrawdown = -8.5

  return (
    <div className="p-4 lg:p-8 space-y-6">
      {/* Header */}
      <div>
        <h1 className="text-3xl font-bold text-white mb-2">Analytics</h1>
        <p className="text-trading-light-gray">
          Strategy performance and insights
        </p>
      </div>

      {/* Key Metrics */}
      <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
        <div className="glass rounded-xl p-6">
          <div className="flex items-center gap-3 mb-2">
            <Target className="w-5 h-5 text-trading-green" />
            <p className="text-sm text-trading-light-gray">Win Rate</p>
          </div>
          <p className="text-2xl font-bold text-white">{winRate.toFixed(1)}%</p>
          <p className="text-xs text-trading-light-gray mt-1">145 wins / 102 losses</p>
        </div>

        <div className="glass rounded-xl p-6">
          <div className="flex items-center gap-3 mb-2">
            <TrendingUp className="w-5 h-5 text-trading-blue" />
            <p className="text-sm text-trading-light-gray">Sharpe Ratio</p>
          </div>
          <p className="text-2xl font-bold text-white">{avgSharpeRatio.toFixed(2)}</p>
          <p className="text-xs text-trading-light-gray mt-1">Average across models</p>
        </div>

        <div className="glass rounded-xl p-6">
          <div className="flex items-center gap-3 mb-2">
            <Activity className="w-5 h-5 text-trading-yellow" />
            <p className="text-sm text-trading-light-gray">Total Trades</p>
          </div>
          <p className="text-2xl font-bold text-white">{totalTrades}</p>
          <p className="text-xs text-trading-light-gray mt-1">All strategies</p>
        </div>

        <div className="glass rounded-xl p-6">
          <div className="flex items-center gap-3 mb-2">
            <TrendingDown className="w-5 h-5 text-trading-red" />
            <p className="text-sm text-trading-light-gray">Max Drawdown</p>
          </div>
          <p className="text-2xl font-bold text-trading-red">{maxDrawdown.toFixed(1)}%</p>
          <p className="text-xs text-trading-light-gray mt-1">Peak to trough</p>
        </div>
      </div>

      {/* Charts Row 1: Supervised vs Unsupervised */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Real: XGBoost Portfolio vs QQQ */}
        <div className="glass rounded-xl p-6">
          <h2 className="text-xl font-bold text-white mb-2">Portfolio vs NASDAQ (QQQ)</h2>
          <p className="text-xs text-trading-light-gray mb-4">
            Equity curve from XGBoost signals vs QQQ benchmark (from Python backtest)
          </p>
          {equityCurve.length === 0 ? (
            <div className="flex items-center justify-center h-[300px] text-trading-light-gray">
              <div className="text-center">
                <p className="text-sm mb-2">No portfolio data found</p>
                <p className="text-xs mb-4">
                  Run the real-time prediction script:
                </p>
                <div className="bg-trading-gray p-3 rounded-lg text-left text-xs font-mono">
                  <p>python run_realtime_predictions.py</p>
                </div>
                <p className="text-xs mt-2">Then refresh this page</p>
              </div>
            </div>
          ) : (
            <ResponsiveContainer width="100%" height={300}>
              <LineChart data={equityCurve.map((point: any) => ({
                ...point,
                date: typeof point.date === 'string' ? point.date : new Date(point.date).toISOString().split('T')[0]
              }))}>
                <CartesianGrid strokeDasharray="3 3" stroke="#2a2e39" />
                <XAxis 
                  dataKey="date" 
                  stroke="#9ca3af"
                  tickFormatter={(value) => {
                    try {
                      const date = new Date(value)
                      if (isNaN(date.getTime())) return value
                      return date.toLocaleDateString('en-US', { month: 'short', day: 'numeric' })
                    } catch {
                      return value
                    }
                  }}
                />
                <YAxis stroke="#9ca3af" />
                <Tooltip
                  contentStyle={{
                    backgroundColor: '#1e222d',
                    border: '1px solid #2a2e39',
                    borderRadius: '8px',
                  }}
                  labelFormatter={(value) => {
                    try {
                      const date = new Date(value)
                      if (isNaN(date.getTime())) return value
                      return date.toLocaleDateString('en-US', { year: 'numeric', month: 'short', day: 'numeric' })
                    } catch {
                      return value
                    }
                  }}
                  formatter={(value: any) => {
                    return typeof value === 'number' ? value.toFixed(4) : value
                  }}
                />
                <Line
                  type="monotone"
                  dataKey="portfolio_eq"
                  name="XGBoost Portfolio"
                  stroke="#26a69a"
                  strokeWidth={2}
                  dot={false}
                  connectNulls={false}
                />
                <Line
                  type="monotone"
                  dataKey="qqq_eq"
                  name="QQQ"
                  stroke="#2962ff"
                  strokeWidth={2}
                  dot={false}
                  connectNulls={false}
                />
              </LineChart>
            </ResponsiveContainer>
          )}
        </div>

        {/* Unsupervised Strategy vs SPY (from research notebook, if exported) */}
        <div className="glass rounded-xl p-6">
          <h2 className="text-xl font-bold text-white mb-2">Unsupervised Strategy vs SPY</h2>
          <p className="text-xs text-trading-light-gray mb-4">
            Equity curve from original unsupervised clustering strategy vs SPY benchmark
          </p>
          {unsupCurve.length === 0 ? (
            <div className="flex items-center justify-center h-[300px] text-trading-light-gray">
              <div className="text-center">
                <p className="text-sm mb-2">No data available</p>
                <p className="text-xs">
                  Run <code className="bg-trading-gray px-2 py-1 rounded">generate_unsupervised_csv.py</code> or export from your unsupervised notebook
                </p>
              </div>
            </div>
          ) : (
            <ResponsiveContainer width="100%" height={300}>
              <LineChart data={unsupCurve}>
                <CartesianGrid strokeDasharray="3 3" stroke="#2a2e39" />
                <XAxis dataKey="date" stroke="#9ca3af" />
                <YAxis stroke="#9ca3af" />
                <Tooltip
                  contentStyle={{
                    backgroundColor: '#1e222d',
                    border: '1px solid #2a2e39',
                    borderRadius: '8px',
                  }}
                />
                <Line
                  type="monotone"
                  dataKey="strategy_eq"
                  name="Unsupervised Strategy"
                  stroke="#ffb800"
                  strokeWidth={2}
                  dot={false}
                />
                <Line
                  type="monotone"
                  dataKey="spy_eq"
                  name="SPY"
                  stroke="#ef5350"
                  strokeWidth={2}
                  dot={false}
                />
              </LineChart>
            </ResponsiveContainer>
          )}
        </div>
      </div>

      {/* Strategy Comparison */}
      <div className="glass rounded-xl p-6">
        <h2 className="text-xl font-bold text-white mb-4">Strategy Performance</h2>
        <div className="overflow-x-auto">
          <table className="w-full">
            <thead className="bg-trading-gray border-b border-trading-light-gray">
              <tr>
                <th className="px-6 py-4 text-left text-sm font-semibold text-trading-light-gray">
                  Model
                </th>
                <th className="px-6 py-4 text-left text-sm font-semibold text-trading-light-gray">
                  Trades
                </th>
                <th className="px-6 py-4 text-left text-sm font-semibold text-trading-light-gray">
                  Win Rate
                </th>
                <th className="px-6 py-4 text-left text-sm font-semibold text-trading-light-gray">
                  Sharpe Ratio
                </th>
                <th className="px-6 py-4 text-left text-sm font-semibold text-trading-light-gray">
                  Performance
                </th>
              </tr>
            </thead>
            <tbody>
              {strategyData.map((strategy) => (
                <tr
                  key={strategy.name}
                  className="border-b border-trading-light-gray hover:bg-trading-gray transition-colors"
                >
                  <td className="px-6 py-4">
                    <span className="font-semibold text-white">{strategy.name}</span>
                  </td>
                  <td className="px-6 py-4 text-white">{strategy.trades}</td>
                  <td className="px-6 py-4">
                    <div className="flex items-center gap-2">
                      <div className="flex-1 bg-trading-gray rounded-full h-2">
                        <div
                          className="bg-trading-green h-2 rounded-full"
                          style={{ width: `${strategy.winRate}%` }}
                        />
                      </div>
                      <span className="text-white text-sm">{strategy.winRate}%</span>
                    </div>
                  </td>
                  <td className="px-6 py-4">
                    <span className="text-white font-semibold">{strategy.sharpeRatio.toFixed(2)}</span>
                  </td>
                  <td className="px-6 py-4">
                    <span className={`px-2 py-1 rounded text-xs font-semibold ${
                      strategy.sharpeRatio > 1.5
                        ? 'bg-trading-green/20 text-trading-green'
                        : strategy.sharpeRatio > 1.0
                        ? 'bg-trading-yellow/20 text-trading-yellow'
                        : 'bg-trading-red/20 text-trading-red'
                    }`}>
                      {strategy.sharpeRatio > 1.5 ? 'Excellent' : strategy.sharpeRatio > 1.0 ? 'Good' : 'Fair'}
                    </span>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>

      {/* Trade Volume Chart */}
      <div className="glass rounded-xl p-6">
        <h2 className="text-xl font-bold text-white mb-4">Trade Volume Over Time</h2>
        <ResponsiveContainer width="100%" height={300}>
          <LineChart data={performanceData}>
            <CartesianGrid strokeDasharray="3 3" stroke="#2a2e39" />
            <XAxis dataKey="month" stroke="#9ca3af" />
            <YAxis stroke="#9ca3af" />
            <Tooltip
              contentStyle={{
                backgroundColor: '#1e222d',
                border: '1px solid #2a2e39',
                borderRadius: '8px',
              }}
            />
            <Line
              type="monotone"
              dataKey="trades"
              stroke="#2962ff"
              strokeWidth={2}
              dot={{ fill: '#2962ff', r: 4 }}
            />
          </LineChart>
        </ResponsiveContainer>
      </div>
    </div>
  )
}

