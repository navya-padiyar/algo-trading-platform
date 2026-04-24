'use client'

import { useEffect, useState } from 'react'
import { useAuth } from '@/contexts/AuthContext'
import { useRouter } from 'next/navigation'
import {
  TrendingUp,
  TrendingDown,
  DollarSign,
  Activity,
  ArrowUpRight,
  ArrowDownRight,
  Wallet,
} from 'lucide-react'
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, AreaChart, Area } from 'recharts'

// Mock data
const mockAccountData = {
  currentBalance: 125000.50,
  totalValue: 142350.75,
  dayChange: 2340.25,
  dayChangePercent: 1.67,
  totalProfit: 17350.75,
  totalProfitPercent: 13.88,
}

const mockTrades = [
  { id: 1, ticker: 'AAPL', type: 'BUY', quantity: 10, price: 175.50, timestamp: '2024-01-15 10:30:00' },
  { id: 2, ticker: 'MSFT', type: 'SELL', quantity: 5, price: 380.25, timestamp: '2024-01-15 11:15:00' },
  { id: 3, ticker: 'GOOGL', type: 'BUY', quantity: 8, price: 142.80, timestamp: '2024-01-15 14:20:00' },
]

const mockHoldings = [
  { ticker: 'AAPL', quantity: 10, avgPrice: 175.50, currentPrice: 178.25, value: 1782.50, change: 27.50, changePercent: 1.57 },
  { ticker: 'MSFT', quantity: 5, avgPrice: 375.00, currentPrice: 382.10, value: 1910.50, change: 35.50, changePercent: 1.89 },
  { ticker: 'GOOGL', quantity: 8, avgPrice: 140.00, currentPrice: 145.30, value: 1162.40, change: 42.40, changePercent: 3.79 },
]

const chartData = [
  { date: 'Jan 1', value: 120000 },
  { date: 'Jan 8', value: 122500 },
  { date: 'Jan 15', value: 125000 },
  { date: 'Jan 22', value: 128000 },
  { date: 'Jan 29', value: 130500 },
  { date: 'Feb 5', value: 132000 },
  { date: 'Feb 12', value: 135000 },
  { date: 'Feb 19', value: 138000 },
  { date: 'Feb 26', value: 140000 },
  { date: 'Mar 5', value: 142350 },
]

export default function DashboardPage() {
  const { user, loading } = useAuth()
  const router = useRouter()

  useEffect(() => {
    if (!loading && !user) {
      router.push('/login')
    }
  }, [user, loading, router])

  if (loading) {
    return (
      <div className="flex items-center justify-center min-h-screen">
        <div className="animate-spin rounded-full h-12 w-12 border-t-2 border-b-2 border-trading-green"></div>
      </div>
    )
  }

  return (
    <div className="p-4 lg:p-8 space-y-6">
      {/* Header */}
      <div>
        <h1 className="text-3xl font-bold text-white mb-2">Dashboard</h1>
        <p className="text-trading-light-gray">
          Welcome back, {user?.name}
        </p>
      </div>

      {/* Account Overview Cards */}
      <div className="grid grid-cols-1 md:grid-cols-2 lg:grid-cols-4 gap-4">
        <div className="glass rounded-xl p-6">
          <div className="flex items-center justify-between mb-4">
            <div className="p-3 bg-trading-green/20 rounded-lg">
              <DollarSign className="w-6 h-6 text-trading-green" />
            </div>
            <span className="text-sm text-trading-light-gray">Total Value</span>
          </div>
          <p className="text-2xl font-bold text-white">
            ${mockAccountData.totalValue.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 })}
          </p>
          <div className="flex items-center gap-2 mt-2">
            <ArrowUpRight className="w-4 h-4 text-trading-green" />
            <span className="text-sm text-trading-green">
              +{mockAccountData.dayChangePercent}%
            </span>
          </div>
        </div>

        <div className="glass rounded-xl p-6">
          <div className="flex items-center justify-between mb-4">
            <div className="p-3 bg-trading-blue/20 rounded-lg">
              <Wallet className="w-6 h-6 text-trading-blue" />
            </div>
            <span className="text-sm text-trading-light-gray">Cash Balance</span>
          </div>
          <p className="text-2xl font-bold text-white">
            ${mockAccountData.currentBalance.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 })}
          </p>
        </div>

        <div className="glass rounded-xl p-6">
          <div className="flex items-center justify-between mb-4">
            <div className="p-3 bg-trading-green/20 rounded-lg">
              <TrendingUp className="w-6 h-6 text-trading-green" />
            </div>
            <span className="text-sm text-trading-light-gray">Day Change</span>
          </div>
          <p className="text-2xl font-bold text-white">
            +${mockAccountData.dayChange.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 })}
          </p>
          <div className="flex items-center gap-2 mt-2">
            <ArrowUpRight className="w-4 h-4 text-trading-green" />
            <span className="text-sm text-trading-green">
              +{mockAccountData.dayChangePercent}%
            </span>
          </div>
        </div>

        <div className="glass rounded-xl p-6">
          <div className="flex items-center justify-between mb-4">
            <div className="p-3 bg-trading-yellow/20 rounded-lg">
              <Activity className="w-6 h-6 text-trading-yellow" />
            </div>
            <span className="text-sm text-trading-light-gray">Total Profit</span>
          </div>
          <p className="text-2xl font-bold text-white">
            +${mockAccountData.totalProfit.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 })}
          </p>
          <div className="flex items-center gap-2 mt-2">
            <ArrowUpRight className="w-4 h-4 text-trading-green" />
            <span className="text-sm text-trading-green">
              +{mockAccountData.totalProfitPercent}%
            </span>
          </div>
        </div>
      </div>

      {/* Chart */}
      <div className="glass rounded-xl p-6">
        <h2 className="text-xl font-bold text-white mb-4">Portfolio Performance</h2>
        <ResponsiveContainer width="100%" height={300}>
          <AreaChart data={chartData}>
            <defs>
              <linearGradient id="colorValue" x1="0" y1="0" x2="0" y2="1">
                <stop offset="5%" stopColor="#26a69a" stopOpacity={0.3}/>
                <stop offset="95%" stopColor="#26a69a" stopOpacity={0}/>
              </linearGradient>
            </defs>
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
            <Area
              type="monotone"
              dataKey="value"
              stroke="#26a69a"
              fillOpacity={1}
              fill="url(#colorValue)"
            />
          </AreaChart>
        </ResponsiveContainer>
      </div>

      {/* Recent Trades & Holdings */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Recent Trades */}
        <div className="glass rounded-xl p-6">
          <h2 className="text-xl font-bold text-white mb-4">Recent Trades</h2>
          <div className="space-y-3">
            {mockTrades.map((trade) => (
              <div
                key={trade.id}
                className="flex items-center justify-between p-4 bg-trading-gray rounded-lg hover:bg-trading-light-gray transition-colors"
              >
                <div className="flex items-center gap-4">
                  <div
                    className={`p-2 rounded-lg ${
                      trade.type === 'BUY'
                        ? 'bg-trading-green/20'
                        : 'bg-trading-red/20'
                    }`}
                  >
                    {trade.type === 'BUY' ? (
                      <TrendingUp className="w-5 h-5 text-trading-green" />
                    ) : (
                      <TrendingDown className="w-5 h-5 text-trading-red" />
                    )}
                  </div>
                  <div>
                    <p className="font-semibold text-white">{trade.ticker}</p>
                    <p className="text-sm text-trading-light-gray">
                      {trade.quantity} shares @ ${trade.price}
                    </p>
                  </div>
                </div>
                <div className="text-right">
                  <p className="text-sm text-trading-light-gray">{trade.timestamp}</p>
                  <p
                    className={`text-sm font-semibold ${
                      trade.type === 'BUY' ? 'text-trading-green' : 'text-trading-red'
                    }`}
                  >
                    {trade.type}
                  </p>
                </div>
              </div>
            ))}
          </div>
        </div>

        {/* Top Holdings */}
        <div className="glass rounded-xl p-6">
          <h2 className="text-xl font-bold text-white mb-4">Top Holdings</h2>
          <div className="space-y-3">
            {mockHoldings.map((holding) => (
              <div
                key={holding.ticker}
                className="flex items-center justify-between p-4 bg-trading-gray rounded-lg hover:bg-trading-light-gray transition-colors"
              >
                <div>
                  <p className="font-semibold text-white">{holding.ticker}</p>
                  <p className="text-sm text-trading-light-gray">
                    {holding.quantity} shares
                  </p>
                </div>
                <div className="text-right">
                  <p className="font-semibold text-white">
                    ${holding.value.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 })}
                  </p>
                  <div className="flex items-center gap-1 justify-end">
                    {holding.change >= 0 ? (
                      <ArrowUpRight className="w-4 h-4 text-trading-green" />
                    ) : (
                      <ArrowDownRight className="w-4 h-4 text-trading-red" />
                    )}
                    <span
                      className={`text-sm font-semibold ${
                        holding.change >= 0 ? 'text-trading-green' : 'text-trading-red'
                      }`}
                    >
                      {holding.change >= 0 ? '+' : ''}
                      {holding.changePercent.toFixed(2)}%
                    </span>
                  </div>
                </div>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  )
}

