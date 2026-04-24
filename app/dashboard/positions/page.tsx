'use client'

import { useState, useEffect } from 'react'
import { ArrowUpRight, ArrowDownRight, TrendingUp, TrendingDown, BarChart3 } from 'lucide-react'
import { BarChart, Bar, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer, LineChart, Line } from 'recharts'

// Mock positions data
const mockPositions = [
  {
    ticker: 'AAPL',
    positionType: 'LONG',
    quantity: 120,
    entryPrice: 175.50,
    currentPrice: 178.25,
    unrealizedPnL: 330.00,
    unrealizedPnLPercent: 1.88,
    value: 21390.00,
    exposurePercent: 18.5,
    atrRisk: 1.2,
    modelId: 'LSTM-v2.1',
    timeInTrade: '2d 4h',
    entryConfidence: 0.78,
  },
  {
    ticker: 'MSFT',
    positionType: 'LONG',
    quantity: 60,
    entryPrice: 375.00,
    currentPrice: 382.10,
    unrealizedPnL: 426.00,
    unrealizedPnLPercent: 1.89,
    value: 22926.00,
    exposurePercent: 19.8,
    atrRisk: 1.0,
    modelId: 'XGB-v1.5',
    timeInTrade: '1d 6h',
    entryConfidence: 0.71,
  },
  {
    ticker: 'GOOGL',
    positionType: 'LONG',
    quantity: 80,
    entryPrice: 140.00,
    currentPrice: 145.30,
    unrealizedPnL: 424.00,
    unrealizedPnLPercent: 3.03,
    value: 11624.00,
    exposurePercent: 10.0,
    atrRisk: 0.9,
    modelId: 'LSTM-v2.1',
    timeInTrade: '5h',
    entryConfidence: 0.64,
  },
  {
    ticker: 'TSLA',
    positionType: 'SHORT',
    quantity: 150,
    entryPrice: 250.00,
    currentPrice: 248.50,
    unrealizedPnL: 225.00,
    unrealizedPnLPercent: 0.60,
    value: 37275.00,
    exposurePercent: 32.7,
    atrRisk: 1.6,
    modelId: 'XGB-v1.5',
    timeInTrade: '3d 2h',
    entryConfidence: 0.69,
  },
]

const performanceData = [
  { date: 'Jan', pnl: 1200 },
  { date: 'Feb', pnl: 2100 },
  { date: 'Mar', pnl: 1800 },
  { date: 'Apr', pnl: 2500 },
  { date: 'May', pnl: 3200 },
  { date: 'Jun', pnl: 2800 },
]

export default function PositionsPage() {
  const [selectedPosition, setSelectedPosition] = useState<string | null>(null)
  const [positions, setPositions] = useState(mockPositions)
  const [isLoading, setIsLoading] = useState(true)

  // Fetch real positions from backend API
  useEffect(() => {
    const fetchPositions = async () => {
      try {
        const { getPositions } = await import('@/lib/api')
        const data = await getPositions(1) // Account ID 1
        
        if (data && data.length > 0) {
          // Transform backend data to match frontend format
          const transformedPositions = data.map((pos: any) => ({
            ticker: pos.ticker,
            positionType: pos.position_type,
            quantity: pos.quantity,
            entryPrice: pos.entry_price,
            currentPrice: pos.current_price,
            unrealizedPnL: pos.unrealized_pnl,
            unrealizedPnLPercent: pos.unrealized_pnl_percent,
            value: pos.value,
            exposurePercent: pos.exposure_percent || 0,
            atrRisk: 1.0, // Default
            modelId: pos.model_name || 'N/A',
            timeInTrade: 'N/A',
            entryConfidence: 0.7
          }))
          setPositions(transformedPositions)
        }
      } catch (error) {
        console.error('Failed to load positions from backend, using mock data', error)
        // Keep mock data as fallback
      } finally {
        setIsLoading(false)
      }
    }
    
    fetchPositions()
    
    // Refresh every 5 seconds
    const interval = setInterval(fetchPositions, 5000)
    return () => clearInterval(interval)
  }, [])

  const totalPnL = positions.reduce((sum, p) => sum + p.unrealizedPnL, 0)
  const totalValue = positions.reduce((sum, p) => sum + p.value, 0)
  const totalExposure = positions.reduce((sum, p) => sum + (p.exposurePercent || 0), 0)
  const longPositions = positions.filter((p) => p.positionType === 'LONG')
  const shortPositions = positions.filter((p) => p.positionType === 'SHORT')

  if (isLoading) {
    return (
      <div className="p-4 lg:p-8">
        <div className="text-white">Loading positions...</div>
      </div>
    )
  }

  return (
    <div className="p-4 lg:p-8 space-y-6">
      {/* Header */}
      <div>
        <h1 className="text-3xl font-bold text-white mb-2">Positions</h1>
        <p className="text-trading-light-gray">
          Real-time position tracking and P&L analysis
        </p>
        {positions.length === 0 && (
          <p className="text-yellow-400 mt-2">
            No positions found. Place an order from the Trading page to see positions here.
          </p>
        )}
      </div>

      {/* Summary Cards */}
      <div className="grid grid-cols-1 md:grid-cols-5 gap-4">
        <div className="glass rounded-xl p-6">
          <p className="text-sm text-trading-light-gray mb-2">Total Positions</p>
          <p className="text-2xl font-bold text-white">{positions.length}</p>
        </div>
        <div className="glass rounded-xl p-6">
          <p className="text-sm text-trading-light-gray mb-2">Total Value</p>
          <p className="text-2xl font-bold text-white">
            ${totalValue.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 })}
          </p>
        </div>
        <div className="glass rounded-xl p-6">
          <p className="text-sm text-trading-light-gray mb-2">Unrealized P&L</p>
          <div className="flex items-center gap-2">
            {totalPnL >= 0 ? (
              <ArrowUpRight className="w-5 h-5 text-trading-green" />
            ) : (
              <ArrowDownRight className="w-5 h-5 text-trading-red" />
            )}
            <p
              className={`text-2xl font-bold ${
                totalPnL >= 0 ? 'text-trading-green' : 'text-trading-red'
              }`}
            >
              {totalPnL >= 0 ? '+' : ''}
              ${totalPnL.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 })}
            </p>
          </div>
        </div>
        <div className="glass rounded-xl p-6">
          <p className="text-sm text-trading-light-gray mb-2">Portfolio Exposure</p>
          <p className="text-2xl font-bold text-white">
            {totalExposure.toFixed(1)}%
          </p>
          <p className="text-xs text-trading-mid-gray mt-1">Sum of position exposure %</p>
        </div>
        <div className="glass rounded-xl p-6">
          <p className="text-sm text-trading-light-gray mb-2">Long / Short</p>
          <div className="flex items-center gap-4">
            <div>
              <p className="text-lg font-bold text-trading-green">{longPositions.length}</p>
              <p className="text-xs text-trading-light-gray">Long</p>
            </div>
            <div>
              <p className="text-lg font-bold text-trading-red">{shortPositions.length}</p>
              <p className="text-xs text-trading-light-gray">Short</p>
            </div>
          </div>
        </div>
      </div>

      {/* Charts */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* P&L Performance */}
        <div className="glass rounded-xl p-6">
          <h2 className="text-xl font-bold text-white mb-4">P&L Performance</h2>
          <ResponsiveContainer width="100%" height={300}>
            <BarChart data={performanceData}>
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
              <Bar dataKey="pnl" fill="#26a69a" radius={[8, 8, 0, 0]} />
            </BarChart>
          </ResponsiveContainer>
        </div>

        {/* Position Distribution */}
        <div className="glass rounded-xl p-6">
          <h2 className="text-xl font-bold text-white mb-4">Position Distribution</h2>
          <ResponsiveContainer width="100%" height={300}>
            <LineChart data={positions.map(p => ({ ticker: p.ticker, value: p.value }))}>
              <CartesianGrid strokeDasharray="3 3" stroke="#2a2e39" />
              <XAxis dataKey="ticker" stroke="#9ca3af" />
              <YAxis stroke="#9ca3af" />
              <Tooltip
                contentStyle={{
                  backgroundColor: '#1e222d',
                  border: '1px solid #2a2e39',
                  borderRadius: '8px',
                }}
              />
              <Line type="monotone" dataKey="value" stroke="#26a69a" strokeWidth={2} />
            </LineChart>
          </ResponsiveContainer>
        </div>
      </div>

      {/* Positions Table */}
      <div className="glass rounded-xl p-6">
        <h2 className="text-xl font-bold text-white mb-4">Open Positions</h2>
        <div className="overflow-x-auto">
          <table className="w-full">
            <thead>
              <tr className="border-b border-trading-light-gray">
                <th className="text-left py-3 px-4 text-trading-light-gray font-semibold">Ticker</th>
                <th className="text-left py-3 px-4 text-trading-light-gray font-semibold">Type</th>
                <th className="text-left py-3 px-4 text-trading-light-gray font-semibold">Quantity</th>
                <th className="text-left py-3 px-4 text-trading-light-gray font-semibold">Entry Price</th>
                <th className="text-left py-3 px-4 text-trading-light-gray font-semibold">Current Price</th>
                <th className="text-left py-3 px-4 text-trading-light-gray font-semibold">Unrealized P&L</th>
                <th className="text-left py-3 px-4 text-trading-light-gray font-semibold">Value</th>
                <th className="text-left py-3 px-4 text-trading-light-gray font-semibold">Exposure</th>
                <th className="text-left py-3 px-4 text-trading-light-gray font-semibold">Model</th>
              </tr>
            </thead>
            <tbody>
              {positions.map((position) => (
                <tr
                  key={position.ticker}
                  className="border-b border-trading-light-gray/20 hover:bg-trading-light-gray/10 cursor-pointer"
                  onClick={() => setSelectedPosition(position.ticker)}
                >
                  <td className="py-3 px-4">
                    <span className="font-semibold text-white">{position.ticker}</span>
                  </td>
                  <td className="py-3 px-4">
                    <span
                      className={`px-2 py-1 rounded text-xs font-semibold ${
                        position.positionType === 'LONG'
                          ? 'bg-trading-green/20 text-trading-green'
                          : 'bg-trading-red/20 text-trading-red'
                      }`}
                    >
                      {position.positionType}
                    </span>
                  </td>
                  <td className="py-3 px-4 text-white">{position.quantity}</td>
                  <td className="py-3 px-4 text-white">${position.entryPrice.toFixed(2)}</td>
                  <td className="py-3 px-4 text-white">${position.currentPrice.toFixed(2)}</td>
                  <td className="py-3 px-4">
                    <div className="flex items-center gap-2">
                      {position.unrealizedPnL >= 0 ? (
                        <TrendingUp className="w-4 h-4 text-trading-green" />
                      ) : (
                        <TrendingDown className="w-4 h-4 text-trading-red" />
                      )}
                      <span
                        className={`font-semibold ${
                          position.unrealizedPnL >= 0 ? 'text-trading-green' : 'text-trading-red'
                        }`}
                      >
                        {position.unrealizedPnL >= 0 ? '+' : ''}
                        ${position.unrealizedPnL.toFixed(2)} ({position.unrealizedPnLPercent >= 0 ? '+' : ''}
                        {position.unrealizedPnLPercent.toFixed(2)}%)
                      </span>
                    </div>
                  </td>
                  <td className="py-3 px-4 text-white">
                    ${position.value.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 })}
                  </td>
                  <td className="py-3 px-4 text-white">{position.exposurePercent.toFixed(1)}%</td>
                  <td className="py-3 px-4">
                    <span className="text-trading-blue text-sm">{position.modelId}</span>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
          {positions.length === 0 && (
            <div className="text-center py-12">
              <p className="text-trading-light-gray">No open positions</p>
            </div>
          )}
        </div>
      </div>
    </div>
  )
}
