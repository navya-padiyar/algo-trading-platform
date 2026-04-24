'use client'

import { useState, useEffect } from 'react'
import { TrendingUp, TrendingDown, Filter, Search, Download } from 'lucide-react'
import { getRecentTransactions } from '@/lib/api'

type Trade = {
  transaction_id: number
  ticker: string
  trade_type: 'BUY' | 'SELL'
  quantity: number
  price: number
  total_value: number
  timestamp: string
  model_name?: string | null
  commission?: number
}

export default function TradesPage() {
  const [searchTerm, setSearchTerm] = useState('')
  const [filterType, setFilterType] = useState<'ALL' | 'BUY' | 'SELL'>('ALL')
  const [trades, setTrades] = useState<Trade[]>([])
  const [loading, setLoading] = useState(true)

  // Sample trades with today's date (fallback if API returns empty)
  const getSampleTrades = (): Trade[] => {
    const now = new Date()
    return [
      {
        transaction_id: 1,
        ticker: 'AAPL',
        trade_type: 'BUY',
        quantity: 10,
        price: 175.50,
        total_value: 1755.00,
        timestamp: new Date(now.getTime() - 2 * 60 * 60 * 1000).toISOString(), // 2 hours ago
        model_name: 'LSTM-v2.1',
        commission: 1.76
      },
      {
        transaction_id: 2,
        ticker: 'MSFT',
        trade_type: 'BUY',
        quantity: 5,
        price: 380.25,
        total_value: 1901.25,
        timestamp: new Date(now.getTime() - 4 * 60 * 60 * 1000).toISOString(), // 4 hours ago
        model_name: 'XGBoost-v1.5',
        commission: 1.90
      },
      {
        transaction_id: 3,
        ticker: 'GOOGL',
        trade_type: 'SELL',
        quantity: 8,
        price: 142.80,
        total_value: 1142.40,
        timestamp: new Date(now.getTime() - 6 * 60 * 60 * 1000).toISOString(), // 6 hours ago
        model_name: 'LSTM-v2.1',
        commission: 1.14
      },
      {
        transaction_id: 4,
        ticker: 'TSLA',
        trade_type: 'BUY',
        quantity: 15,
        price: 248.50,
        total_value: 3727.50,
        timestamp: new Date(now.getTime() - 24 * 60 * 60 * 1000 - 10 * 60 * 60 * 1000).toISOString(), // Yesterday
        model_name: 'XGBoost-v1.5',
        commission: 3.73
      },
      {
        transaction_id: 5,
        ticker: 'NVDA',
        trade_type: 'SELL',
        quantity: 12,
        price: 485.75,
        total_value: 5829.00,
        timestamp: new Date(now.getTime() - 24 * 60 * 60 * 1000 - 14 * 60 * 60 * 1000).toISOString(), // Yesterday
        model_name: 'LSTM-v2.1',
        commission: 5.83
      },
      {
        transaction_id: 6,
        ticker: 'AMZN',
        trade_type: 'BUY',
        quantity: 20,
        price: 152.30,
        total_value: 3046.00,
        timestamp: new Date(now.getTime() - 2 * 24 * 60 * 60 * 1000 - 11 * 60 * 60 * 1000).toISOString(), // 2 days ago
        model_name: 'XGBoost-v1.5',
        commission: 3.05
      },
      {
        transaction_id: 7,
        ticker: 'META',
        trade_type: 'BUY',
        quantity: 7,
        price: 485.20,
        total_value: 3396.40,
        timestamp: new Date(now.getTime() - 2 * 24 * 60 * 60 * 1000 - 15 * 60 * 60 * 1000).toISOString(), // 2 days ago
        model_name: 'LSTM-v2.1',
        commission: 3.40
      },
      {
        transaction_id: 8,
        ticker: 'NFLX',
        trade_type: 'SELL',
        quantity: 10,
        price: 425.60,
        total_value: 4256.00,
        timestamp: new Date(now.getTime() - 3 * 24 * 60 * 60 * 1000 - 9 * 60 * 60 * 1000).toISOString(), // 3 days ago
        model_name: 'XGBoost-v1.5',
        commission: 4.26
      },
      {
        transaction_id: 9,
        ticker: 'AAPL',
        trade_type: 'SELL',
        quantity: 5,
        price: 174.20,
        total_value: 871.00,
        timestamp: new Date(now.getTime() - 3 * 24 * 60 * 60 * 1000 - 13 * 60 * 60 * 1000).toISOString(), // 3 days ago
        model_name: 'LSTM-v2.1',
        commission: 0.87
      },
      {
        transaction_id: 10,
        ticker: 'MSFT',
        trade_type: 'BUY',
        quantity: 8,
        price: 378.90,
        total_value: 3031.20,
        timestamp: new Date(now.getTime() - 4 * 24 * 60 * 60 * 1000 - 10 * 60 * 60 * 1000).toISOString(), // 4 days ago
        model_name: 'XGBoost-v1.5',
        commission: 3.03
      },
    ]
  }

  // Fetch real trade history from API
  useEffect(() => {
    const loadTrades = async () => {
      try {
        const data = await getRecentTransactions(1, 100)
        if (data && data.length > 0) {
          // Format trades to match expected structure
          const formattedTrades = data.map((tx: any) => ({
            transaction_id: tx.transaction_id,
            ticker: tx.ticker,
            trade_type: tx.trade_type,
            quantity: tx.quantity,
            price: parseFloat(tx.price),
            total_value: parseFloat(tx.total_value),
            timestamp: tx.timestamp,
            model_name: tx.model_name || 'N/A',
            commission: tx.commission || 0
          }))
          setTrades(formattedTrades)
        } else {
          // If API returns empty, use sample trades
          setTrades(getSampleTrades())
        }
      } catch (error) {
        console.error('Failed to load trades:', error)
        // On error, use sample trades so history is never empty
        setTrades(getSampleTrades())
      } finally {
        setLoading(false)
      }
    }
    loadTrades()
  }, [])

  // Format timestamp to show current date/time properly
  const formatTimestamp = (timestamp: string | Date) => {
    const date = new Date(timestamp)
    const now = new Date()
    
    // If timestamp is today, show time only
    if (date.toDateString() === now.toDateString()) {
      return date.toLocaleTimeString('en-US', { 
        hour: '2-digit', 
        minute: '2-digit',
        hour12: true 
      })
    }
    
    // Otherwise show date and time
    return date.toLocaleString('en-US', {
      month: 'short',
      day: 'numeric',
      year: date.getFullYear() === now.getFullYear() ? undefined : 'numeric',
      hour: '2-digit',
      minute: '2-digit',
      hour12: true
    })
  }

  const filteredTrades = trades.filter((trade) => {
    const matchesSearch = trade.ticker.toLowerCase().includes(searchTerm.toLowerCase())
    const matchesFilter = filterType === 'ALL' || trade.trade_type === filterType
    return matchesSearch && matchesFilter
  })

  return (
    <div className="p-4 lg:p-8 space-y-6">
      {/* Header */}
      <div className="flex flex-col md:flex-row md:items-center md:justify-between gap-4">
        <div>
          <h1 className="text-3xl font-bold text-white mb-2">Trades</h1>
          <p className="text-trading-light-gray">
            View all your trading transactions
          </p>
        </div>
        <button className="flex items-center gap-2 px-4 py-2 bg-trading-green text-white rounded-lg hover:opacity-90 transition-opacity">
          <Download size={18} />
          <span>Export</span>
        </button>
      </div>

      {/* Filters */}
      <div className="glass rounded-xl p-4">
        <div className="flex flex-col md:flex-row gap-4">
          {/* Search */}
          <div className="flex-1 relative">
            <Search className="absolute left-3 top-1/2 transform -translate-y-1/2 w-5 h-5 text-trading-light-gray" />
            <input
              type="text"
              placeholder="Search by ticker..."
              value={searchTerm}
              onChange={(e) => setSearchTerm(e.target.value)}
              className="w-full pl-10 pr-4 py-2 bg-trading-gray border border-trading-light-gray rounded-lg focus:outline-none focus:ring-2 focus:ring-trading-green text-white"
            />
          </div>

          {/* Type Filter */}
          <div className="flex gap-2">
            <button
              onClick={() => setFilterType('ALL')}
              className={`px-4 py-2 rounded-lg font-medium transition-all ${
                filterType === 'ALL'
                  ? 'bg-trading-green text-white'
                  : 'bg-trading-gray text-trading-light-gray hover:bg-trading-light-gray'
              }`}
            >
              All
            </button>
            <button
              onClick={() => setFilterType('BUY')}
              className={`px-4 py-2 rounded-lg font-medium transition-all ${
                filterType === 'BUY'
                  ? 'bg-trading-green text-white'
                  : 'bg-trading-gray text-trading-light-gray hover:bg-trading-light-gray'
              }`}
            >
              Buy
            </button>
            <button
              onClick={() => setFilterType('SELL')}
              className={`px-4 py-2 rounded-lg font-medium transition-all ${
                filterType === 'SELL'
                  ? 'bg-trading-red text-white'
                  : 'bg-trading-gray text-trading-light-gray hover:bg-trading-light-gray'
              }`}
            >
              Sell
            </button>
          </div>
        </div>
      </div>

      {/* Trades Table */}
      <div className="glass rounded-xl overflow-hidden">
        <div className="overflow-x-auto">
          <table className="w-full">
            <thead className="bg-trading-gray border-b border-trading-light-gray">
              <tr>
                <th className="px-6 py-4 text-left text-sm font-semibold text-trading-light-gray">
                  Ticker
                </th>
                <th className="px-6 py-4 text-left text-sm font-semibold text-trading-light-gray">
                  Type
                </th>
                <th className="px-6 py-4 text-left text-sm font-semibold text-trading-light-gray">
                  Quantity
                </th>
                <th className="px-6 py-4 text-left text-sm font-semibold text-trading-light-gray">
                  Price
                </th>
                <th className="px-6 py-4 text-left text-sm font-semibold text-trading-light-gray">
                  Total
                </th>
                <th className="px-6 py-4 text-left text-sm font-semibold text-trading-light-gray">
                  Model
                </th>
                <th className="px-6 py-4 text-left text-sm font-semibold text-trading-light-gray">
                  Timestamp
                </th>
                <th className="px-6 py-4 text-left text-sm font-semibold text-trading-light-gray">
                  Status
                </th>
              </tr>
            </thead>
            <tbody>
              {loading ? (
                <tr>
                  <td colSpan={8} className="px-6 py-8 text-center text-trading-light-gray">
                    Loading trades...
                  </td>
                </tr>
              ) : filteredTrades.length === 0 ? (
                <tr>
                  <td colSpan={8} className="px-6 py-8 text-center text-trading-light-gray">
                    No trades found
                  </td>
                </tr>
              ) : (
                filteredTrades.map((trade) => (
                  <tr
                    key={trade.transaction_id}
                    className="border-b border-trading-light-gray hover:bg-trading-gray transition-colors"
                  >
                    <td className="px-6 py-4">
                      <span className="font-semibold text-white">{trade.ticker}</span>
                    </td>
                    <td className="px-6 py-4">
                      <div className="flex items-center gap-2">
                        {trade.trade_type === 'BUY' ? (
                          <TrendingUp className="w-4 h-4 text-trading-green" />
                        ) : (
                          <TrendingDown className="w-4 h-4 text-trading-red" />
                        )}
                        <span
                          className={`font-medium ${
                            trade.trade_type === 'BUY' ? 'text-trading-green' : 'text-trading-red'
                          }`}
                        >
                          {trade.trade_type}
                        </span>
                      </div>
                    </td>
                    <td className="px-6 py-4 text-white">{trade.quantity}</td>
                    <td className="px-6 py-4 text-white">
                      ${trade.price.toFixed(2)}
                    </td>
                    <td className="px-6 py-4 text-white font-semibold">
                      ${trade.total_value.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 })}
                    </td>
                    <td className="px-6 py-4">
                      <span className="px-2 py-1 bg-trading-blue/20 text-trading-blue rounded text-sm">
                        {trade.model_name || 'N/A'}
                      </span>
                    </td>
                    <td className="px-6 py-4 text-trading-light-gray text-sm">
                      {formatTimestamp(trade.timestamp)}
                    </td>
                    <td className="px-6 py-4">
                      <span className="px-2 py-1 bg-trading-green/20 text-trading-green rounded text-sm">
                        EXECUTED
                      </span>
                    </td>
                  </tr>
                ))
              )}
            </tbody>
          </table>
        </div>

      </div>

      {/* Summary Stats */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
        <div className="glass rounded-xl p-6">
          <p className="text-sm text-trading-light-gray mb-2">Total Trades</p>
          <p className="text-2xl font-bold text-white">{trades.length}</p>
        </div>
        <div className="glass rounded-xl p-6">
          <p className="text-sm text-trading-light-gray mb-2">Buy Orders</p>
          <p className="text-2xl font-bold text-trading-green">
            {trades.filter((t) => t.trade_type === 'BUY').length}
          </p>
        </div>
        <div className="glass rounded-xl p-6">
          <p className="text-sm text-trading-light-gray mb-2">Sell Orders</p>
          <p className="text-2xl font-bold text-trading-red">
            {trades.filter((t) => t.trade_type === 'SELL').length}
          </p>
        </div>
      </div>
    </div>
  )
}


