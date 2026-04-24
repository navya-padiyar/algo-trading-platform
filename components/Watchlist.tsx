'use client'

import { useState } from 'react'
import { Plus, X, TrendingUp, TrendingDown } from 'lucide-react'

interface WatchlistItem {
  ticker: string
  price: number
  change: number
  changePercent: number
}

interface WatchlistProps {
  items?: WatchlistItem[]
  onSelect?: (ticker: string) => void
  onRemove?: (ticker: string) => void
}

export default function Watchlist({ items = [], onSelect, onRemove }: WatchlistProps) {
  const [showAdd, setShowAdd] = useState(false)
  const [newTicker, setNewTicker] = useState('')

  const defaultItems: WatchlistItem[] = items.length > 0 ? items : [
    { ticker: 'AAPL', price: 178.25, change: 2.75, changePercent: 1.57 },
    { ticker: 'MSFT', price: 382.10, change: 7.10, changePercent: 1.89 },
    { ticker: 'GOOGL', price: 145.30, change: 5.30, changePercent: 3.79 },
    { ticker: 'TSLA', price: 248.50, change: -1.50, changePercent: -0.60 },
  ]

  const handleAdd = () => {
    if (newTicker.trim()) {
      // TODO: Add to watchlist via API
      setNewTicker('')
      setShowAdd(false)
    }
  }

  return (
    <div className="bg-trading-gray rounded-lg border border-trading-light-gray">
      <div className="p-4 border-b border-trading-light-gray flex items-center justify-between">
        <h3 className="font-semibold text-white">Watchlist</h3>
        <button
          onClick={() => setShowAdd(!showAdd)}
          className="p-1 hover:bg-trading-light-gray rounded transition-colors"
        >
          <Plus className="w-4 h-4 text-trading-light-gray" />
        </button>
      </div>

      {showAdd && (
        <div className="p-3 border-b border-trading-light-gray">
          <div className="flex gap-2">
            <input
              type="text"
              value={newTicker}
              onChange={(e) => setNewTicker(e.target.value.toUpperCase())}
              placeholder="Enter ticker"
              className="flex-1 px-3 py-2 bg-trading-dark border border-trading-light-gray rounded text-white text-sm focus:outline-none focus:ring-1 focus:ring-trading-green"
              onKeyPress={(e) => e.key === 'Enter' && handleAdd()}
            />
            <button
              onClick={handleAdd}
              className="px-3 py-2 bg-trading-green text-white rounded text-sm hover:opacity-90"
            >
              Add
            </button>
          </div>
        </div>
      )}

      <div className="divide-y divide-trading-light-gray">
        {defaultItems.map((item) => (
          <div
            key={item.ticker}
            onClick={() => onSelect?.(item.ticker)}
            className="p-3 hover:bg-trading-light-gray cursor-pointer transition-colors flex items-center justify-between group"
          >
            <div className="flex-1">
              <div className="flex items-center gap-2 mb-1">
                <span className="font-semibold text-white">{item.ticker}</span>
                {onRemove && (
                  <button
                    onClick={(e) => {
                      e.stopPropagation()
                      onRemove(item.ticker)
                    }}
                    className="opacity-0 group-hover:opacity-100 p-1 hover:bg-trading-red/20 rounded transition-all"
                  >
                    <X className="w-3 h-3 text-trading-red" />
                  </button>
                )}
              </div>
              <div className="flex items-center gap-3">
                <span className="text-sm text-white">${item.price.toFixed(2)}</span>
                <div className={`flex items-center gap-1 text-xs ${
                  item.change >= 0 ? 'text-trading-green' : 'text-trading-red'
                }`}>
                  {item.change >= 0 ? (
                    <TrendingUp className="w-3 h-3" />
                  ) : (
                    <TrendingDown className="w-3 h-3" />
                  )}
                  <span>
                    {item.change >= 0 ? '+' : ''}
                    {item.changePercent.toFixed(2)}%
                  </span>
                </div>
              </div>
            </div>
          </div>
        ))}
      </div>
    </div>
  )
}

