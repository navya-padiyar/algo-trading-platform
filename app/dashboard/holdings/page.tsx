'use client'

import { useState } from 'react'
import { ArrowUpRight, ArrowDownRight, TrendingUp, Search } from 'lucide-react'
import { PieChart, Pie, Cell, ResponsiveContainer, Tooltip, Legend } from 'recharts'

// Mock holdings data
const mockHoldings = [
  {
    ticker: 'AAPL',
    companyName: 'Apple Inc.',
    quantity: 10,
    avgPrice: 175.50,
    currentPrice: 178.25,
    value: 1782.50,
    change: 27.50,
    changePercent: 1.57,
    sector: 'Technology',
  },
  {
    ticker: 'MSFT',
    companyName: 'Microsoft Corporation',
    quantity: 5,
    avgPrice: 375.00,
    currentPrice: 382.10,
    value: 1910.50,
    change: 35.50,
    changePercent: 1.89,
    sector: 'Technology',
  },
  {
    ticker: 'GOOGL',
    companyName: 'Alphabet Inc.',
    quantity: 8,
    avgPrice: 140.00,
    currentPrice: 145.30,
    value: 1162.40,
    change: 42.40,
    changePercent: 3.79,
    sector: 'Technology',
  },
  {
    ticker: 'TSLA',
    companyName: 'Tesla Inc.',
    quantity: 15,
    avgPrice: 245.00,
    currentPrice: 248.50,
    value: 3727.50,
    change: 52.50,
    changePercent: 2.14,
    sector: 'Automotive',
  },
  {
    ticker: 'NVDA',
    companyName: 'NVIDIA Corporation',
    quantity: 12,
    avgPrice: 480.00,
    currentPrice: 485.75,
    value: 5829.00,
    change: 69.00,
    changePercent: 1.44,
    sector: 'Technology',
  },
  {
    ticker: 'AMZN',
    companyName: 'Amazon.com Inc.',
    quantity: 20,
    avgPrice: 150.00,
    currentPrice: 152.30,
    value: 3046.00,
    change: 46.00,
    changePercent: 1.53,
    sector: 'E-commerce',
  },
]

const COLORS = ['#26a69a', '#2962ff', '#ffb800', '#ef5350', '#9c27b0', '#00bcd4']

export default function HoldingsPage() {
  const [searchTerm, setSearchTerm] = useState('')

  const filteredHoldings = mockHoldings.filter((holding) =>
    holding.ticker.toLowerCase().includes(searchTerm.toLowerCase()) ||
    holding.companyName.toLowerCase().includes(searchTerm.toLowerCase())
  )

  const totalValue = mockHoldings.reduce((sum, h) => sum + h.value, 0)
  const totalChange = mockHoldings.reduce((sum, h) => sum + h.change, 0)
  const totalChangePercent = (totalChange / (totalValue - totalChange)) * 100

  const pieData = mockHoldings.map((h) => ({
    name: h.ticker,
    value: h.value,
  }))

  return (
    <div className="p-4 lg:p-8 space-y-6">
      {/* Header */}
      <div>
        <h1 className="text-3xl font-bold text-white mb-2">Holdings</h1>
        <p className="text-trading-light-gray">
          Your current stock portfolio
        </p>
      </div>

      {/* Summary Cards */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
        <div className="glass rounded-xl p-6">
          <p className="text-sm text-trading-light-gray mb-2">Total Value</p>
          <p className="text-2xl font-bold text-white">
            ${totalValue.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 })}
          </p>
        </div>
        <div className="glass rounded-xl p-6">
          <p className="text-sm text-trading-light-gray mb-2">Total Gain/Loss</p>
          <div className="flex items-center gap-2">
            {totalChange >= 0 ? (
              <ArrowUpRight className="w-5 h-5 text-trading-green" />
            ) : (
              <ArrowDownRight className="w-5 h-5 text-trading-red" />
            )}
            <p
              className={`text-2xl font-bold ${
                totalChange >= 0 ? 'text-trading-green' : 'text-trading-red'
              }`}
            >
              {totalChange >= 0 ? '+' : ''}
              ${totalChange.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 })}
            </p>
          </div>
        </div>
        <div className="glass rounded-xl p-6">
          <p className="text-sm text-trading-light-gray mb-2">Total Return</p>
          <p
            className={`text-2xl font-bold ${
              totalChangePercent >= 0 ? 'text-trading-green' : 'text-trading-red'
            }`}
          >
            {totalChangePercent >= 0 ? '+' : ''}
            {totalChangePercent.toFixed(2)}%
          </p>
        </div>
      </div>

      {/* Chart and Holdings */}
      <div className="grid grid-cols-1 lg:grid-cols-3 gap-6">
        {/* Pie Chart */}
        <div className="lg:col-span-1 glass rounded-xl p-6">
          <h2 className="text-xl font-bold text-white mb-4">Allocation</h2>
          <ResponsiveContainer width="100%" height={300}>
            <PieChart>
              <Pie
                data={pieData}
                cx="50%"
                cy="50%"
                labelLine={false}
                label={({ name, percent }) => `${name} ${(percent * 100).toFixed(0)}%`}
                outerRadius={80}
                fill="#8884d8"
                dataKey="value"
              >
                {pieData.map((entry, index) => (
                  <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
                ))}
              </Pie>
              <Tooltip
                contentStyle={{
                  backgroundColor: '#1e222d',
                  border: '1px solid #2a2e39',
                  borderRadius: '8px',
                }}
              />
            </PieChart>
          </ResponsiveContainer>
        </div>

        {/* Holdings List */}
        <div className="lg:col-span-2 space-y-4">
          {/* Search */}
          <div className="glass rounded-xl p-4">
            <div className="relative">
              <Search className="absolute left-3 top-1/2 transform -translate-y-1/2 w-5 h-5 text-trading-light-gray" />
              <input
                type="text"
                placeholder="Search holdings..."
                value={searchTerm}
                onChange={(e) => setSearchTerm(e.target.value)}
                className="w-full pl-10 pr-4 py-2 bg-trading-gray border border-trading-light-gray rounded-lg focus:outline-none focus:ring-2 focus:ring-trading-green text-white"
              />
            </div>
          </div>

          {/* Holdings Cards */}
          <div className="space-y-3">
            {filteredHoldings.map((holding) => (
              <div
                key={holding.ticker}
                className="glass rounded-xl p-6 hover:bg-trading-light-gray transition-colors"
              >
                <div className="flex items-start justify-between">
                  <div className="flex-1">
                    <div className="flex items-center gap-3 mb-2">
                      <h3 className="text-xl font-bold text-white">{holding.ticker}</h3>
                      <span className="px-2 py-1 bg-trading-blue/20 text-trading-blue rounded text-xs">
                        {holding.sector}
                      </span>
                    </div>
                    <p className="text-sm text-trading-light-gray mb-4">
                      {holding.companyName}
                    </p>
                    <div className="grid grid-cols-2 md:grid-cols-4 gap-4">
                      <div>
                        <p className="text-xs text-trading-light-gray mb-1">Quantity</p>
                        <p className="text-sm font-semibold text-white">{holding.quantity}</p>
                      </div>
                      <div>
                        <p className="text-xs text-trading-light-gray mb-1">Avg Price</p>
                        <p className="text-sm font-semibold text-white">
                          ${holding.avgPrice.toFixed(2)}
                        </p>
                      </div>
                      <div>
                        <p className="text-xs text-trading-light-gray mb-1">Current Price</p>
                        <p className="text-sm font-semibold text-white">
                          ${holding.currentPrice.toFixed(2)}
                        </p>
                      </div>
                      <div>
                        <p className="text-xs text-trading-light-gray mb-1">Value</p>
                        <p className="text-sm font-semibold text-white">
                          ${holding.value.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 })}
                        </p>
                      </div>
                    </div>
                  </div>
                  <div className="ml-6 text-right">
                    <div className="flex items-center gap-2 justify-end mb-2">
                      {holding.change >= 0 ? (
                        <ArrowUpRight className="w-5 h-5 text-trading-green" />
                      ) : (
                        <ArrowDownRight className="w-5 h-5 text-trading-red" />
                      )}
                      <div>
                        <p
                          className={`text-lg font-bold ${
                            holding.change >= 0 ? 'text-trading-green' : 'text-trading-red'
                          }`}
                        >
                          {holding.change >= 0 ? '+' : ''}
                          {holding.changePercent.toFixed(2)}%
                        </p>
                        <p
                          className={`text-sm ${
                            holding.change >= 0 ? 'text-trading-green' : 'text-trading-red'
                          }`}
                        >
                          {holding.change >= 0 ? '+' : ''}${holding.change.toFixed(2)}
                        </p>
                      </div>
                    </div>
                  </div>
                </div>
              </div>
            ))}
          </div>

          {filteredHoldings.length === 0 && (
            <div className="glass rounded-xl p-12 text-center">
              <p className="text-trading-light-gray">No holdings found</p>
            </div>
          )}
        </div>
      </div>
    </div>
  )
}

