'use client'

import { useState } from 'react'
import { Search, TrendingUp, TrendingDown, Plus } from 'lucide-react'
import Watchlist from '@/components/Watchlist'

// Mock market data
const mockStocks = [
  { ticker: 'AAPL', name: 'Apple Inc.', price: 178.25, change: 2.75, changePercent: 1.57, volume: 45234567, sector: 'Technology' },
  { ticker: 'MSFT', name: 'Microsoft Corporation', price: 382.10, change: 7.10, changePercent: 1.89, volume: 23456789, sector: 'Technology' },
  { ticker: 'GOOGL', name: 'Alphabet Inc.', price: 145.30, change: 5.30, changePercent: 3.79, volume: 12345678, sector: 'Technology' },
  { ticker: 'TSLA', name: 'Tesla Inc.', price: 248.50, change: -1.50, changePercent: -0.60, volume: 56789012, sector: 'Automotive' },
  { ticker: 'NVDA', name: 'NVIDIA Corporation', price: 485.75, change: 12.25, changePercent: 2.59, volume: 34567890, sector: 'Technology' },
  { ticker: 'AMZN', name: 'Amazon.com Inc.', price: 152.30, change: 2.30, changePercent: 1.53, volume: 23456789, sector: 'E-commerce' },
  { ticker: 'META', name: 'Meta Platforms Inc.', price: 312.45, change: -3.25, changePercent: -1.03, volume: 18901234, sector: 'Technology' },
  { ticker: 'JPM', name: 'JPMorgan Chase & Co.', price: 145.80, change: 1.20, changePercent: 0.83, volume: 15678901, sector: 'Finance' },
]

export default function MarketsPage() {
  const [searchTerm, setSearchTerm] = useState('')
  const [selectedSector, setSelectedSector] = useState<string>('ALL')
  const [sortBy, setSortBy] = useState<'price' | 'change' | 'volume'>('change')
  const [watchlist, setWatchlist] = useState<string[]>(['AAPL', 'MSFT', 'GOOGL'])

  const sectors = ['ALL', ...Array.from(new Set(mockStocks.map(s => s.sector)))]

  const filteredStocks = mockStocks
    .filter(stock => {
      const matchesSearch = stock.ticker.toLowerCase().includes(searchTerm.toLowerCase()) ||
                           stock.name.toLowerCase().includes(searchTerm.toLowerCase())
      const matchesSector = selectedSector === 'ALL' || stock.sector === selectedSector
      return matchesSearch && matchesSector
    })
    .sort((a, b) => {
      if (sortBy === 'price') return b.price - a.price
      if (sortBy === 'change') return b.changePercent - a.changePercent
      return b.volume - a.volume
    })

  const handleAddToWatchlist = (ticker: string) => {
    if (!watchlist.includes(ticker)) {
      setWatchlist([...watchlist, ticker])
    }
  }

  const handleSelectTicker = (ticker: string) => {
    // Navigate to trading terminal with selected ticker
    window.location.href = `/dashboard/trading?symbol=${ticker}`
  }

  return (
    <div className="p-4 lg:p-8 space-y-6">
      {/* Header */}
      <div>
        <h1 className="text-3xl font-bold text-white mb-2">Markets</h1>
        <p className="text-trading-light-gray">
          Explore stocks and build your watchlist
        </p>
      </div>

      <div className="grid grid-cols-1 lg:grid-cols-4 gap-6">
        {/* Watchlist Sidebar */}
        <div className="lg:col-span-1">
          <Watchlist
            items={mockStocks
              .filter(s => watchlist.includes(s.ticker))
              .map(s => ({
                ticker: s.ticker,
                price: s.price,
                change: s.change,
                changePercent: s.changePercent,
              }))}
            onSelect={handleSelectTicker}
            onRemove={(ticker) => setWatchlist(watchlist.filter(t => t !== ticker))}
          />
        </div>

        {/* Main Markets Content */}
        <div className="lg:col-span-3 space-y-4">
          {/* Filters */}
          <div className="glass rounded-xl p-4">
            <div className="flex flex-col md:flex-row gap-4">
              {/* Search */}
              <div className="flex-1 relative">
                <Search className="absolute left-3 top-1/2 transform -translate-y-1/2 w-5 h-5 text-trading-light-gray" />
                <input
                  type="text"
                  placeholder="Search stocks..."
                  value={searchTerm}
                  onChange={(e) => setSearchTerm(e.target.value)}
                  className="w-full pl-10 pr-4 py-2 bg-trading-gray border border-trading-light-gray rounded-lg focus:outline-none focus:ring-2 focus:ring-trading-green text-white"
                />
              </div>

              {/* Sector Filter */}
              <select
                value={selectedSector}
                onChange={(e) => setSelectedSector(e.target.value)}
                className="px-4 py-2 bg-trading-gray border border-trading-light-gray rounded-lg focus:outline-none focus:ring-2 focus:ring-trading-green text-white"
              >
                {sectors.map(sector => (
                  <option key={sector} value={sector}>{sector}</option>
                ))}
              </select>

              {/* Sort */}
              <select
                value={sortBy}
                onChange={(e) => setSortBy(e.target.value as any)}
                className="px-4 py-2 bg-trading-gray border border-trading-light-gray rounded-lg focus:outline-none focus:ring-2 focus:ring-trading-green text-white"
              >
                <option value="change">Sort by Change</option>
                <option value="price">Sort by Price</option>
                <option value="volume">Sort by Volume</option>
              </select>
            </div>
          </div>

          {/* Stocks Table */}
          <div className="glass rounded-xl overflow-hidden">
            <div className="overflow-x-auto">
              <table className="w-full">
                <thead className="bg-trading-gray border-b border-trading-light-gray">
                  <tr>
                    <th className="px-6 py-4 text-left text-sm font-semibold text-trading-light-gray">
                      Symbol
                    </th>
                    <th className="px-6 py-4 text-left text-sm font-semibold text-trading-light-gray">
                      Company
                    </th>
                    <th className="px-6 py-4 text-left text-sm font-semibold text-trading-light-gray">
                      Price
                    </th>
                    <th className="px-6 py-4 text-left text-sm font-semibold text-trading-light-gray">
                      Change
                    </th>
                    <th className="px-6 py-4 text-left text-sm font-semibold text-trading-light-gray">
                      Volume
                    </th>
                    <th className="px-6 py-4 text-left text-sm font-semibold text-trading-light-gray">
                      Sector
                    </th>
                    <th className="px-6 py-4 text-left text-sm font-semibold text-trading-light-gray">
                      Action
                    </th>
                  </tr>
                </thead>
                <tbody>
                  {filteredStocks.map((stock) => (
                    <tr
                      key={stock.ticker}
                      className="border-b border-trading-light-gray hover:bg-trading-gray transition-colors cursor-pointer"
                      onClick={() => handleSelectTicker(stock.ticker)}
                    >
                      <td className="px-6 py-4">
                        <span className="font-semibold text-white">{stock.ticker}</span>
                      </td>
                      <td className="px-6 py-4">
                        <span className="text-white">{stock.name}</span>
                      </td>
                      <td className="px-6 py-4">
                        <span className="text-white font-semibold">
                          ${stock.price.toFixed(2)}
                        </span>
                      </td>
                      <td className="px-6 py-4">
                        <div className={`flex items-center gap-2 ${
                          stock.change >= 0 ? 'text-trading-green' : 'text-trading-red'
                        }`}>
                          {stock.change >= 0 ? (
                            <TrendingUp className="w-4 h-4" />
                          ) : (
                            <TrendingDown className="w-4 h-4" />
                          )}
                          <span className="font-semibold">
                            {stock.change >= 0 ? '+' : ''}
                            {stock.changePercent.toFixed(2)}%
                          </span>
                        </div>
                      </td>
                      <td className="px-6 py-4 text-white">
                        {(stock.volume / 1000000).toFixed(1)}M
                      </td>
                      <td className="px-6 py-4">
                        <span className="px-2 py-1 bg-trading-blue/20 text-trading-blue rounded text-xs">
                          {stock.sector}
                        </span>
                      </td>
                      <td className="px-6 py-4">
                        <button
                          onClick={(e) => {
                            e.stopPropagation()
                            handleAddToWatchlist(stock.ticker)
                          }}
                          className={`p-2 rounded transition-colors ${
                            watchlist.includes(stock.ticker)
                              ? 'bg-trading-green/20 text-trading-green'
                              : 'bg-trading-gray hover:bg-trading-light-gray text-trading-light-gray'
                          }`}
                        >
                          <Plus className="w-4 h-4" />
                        </button>
                      </td>
                    </tr>
                  ))}
                </tbody>
              </table>
            </div>
          </div>
        </div>
      </div>
    </div>
  )
}

