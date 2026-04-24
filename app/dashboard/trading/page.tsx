'use client'

import { useState, Suspense, useEffect } from 'react'
import { useSearchParams } from 'next/navigation'
import Watchlist from '@/components/Watchlist'
import { TrendingUp } from 'lucide-react'
import { LineChart, Line, XAxis, YAxis, CartesianGrid, Tooltip, ResponsiveContainer } from 'recharts'
import Link from 'next/link'

// Mock chart data
const mockChartData = [
  { time: '09:30', open: 175.2, high: 176.5, low: 174.8, close: 176.0 },
  { time: '10:00', open: 176.0, high: 177.2, low: 175.5, close: 176.8 },
  { time: '10:30', open: 176.8, high: 178.0, low: 176.5, close: 177.5 },
  { time: '11:00', open: 177.5, high: 178.5, low: 177.0, close: 178.2 },
  { time: '11:30', open: 178.2, high: 178.8, low: 177.8, close: 178.5 },
  { time: '12:00', open: 178.5, high: 179.0, low: 178.0, close: 178.3 },
  { time: '12:30', open: 178.3, high: 178.8, low: 178.0, close: 178.6 },
  { time: '13:00', open: 178.6, high: 179.2, low: 178.3, close: 178.9 },
]

type LSTMPrediction = {
  date: string
  ticker: string
  prediction: number
  confidence?: number
}

function TradingContent() {
  const searchParams = useSearchParams()
  const [selectedSymbol, setSelectedSymbol] = useState(searchParams?.get('symbol') || 'AAPL')
  const [orderType, setOrderType] = useState<'BUY' | 'SELL'>('BUY')
  const [orderMethod, setOrderMethod] = useState<'MARKET' | 'LIMIT' | 'STOP'>('MARKET')
  const [quantity, setQuantity] = useState('')
  const [limitPrice, setLimitPrice] = useState('')
  const [stopPrice, setStopPrice] = useState('')
  const [showIndicators, setShowIndicators] = useState(false)
  const [lstmPredictions, setLstmPredictions] = useState<LSTMPrediction[]>([])

  // Load LSTM predictions for selected symbol from backend API (with fallback)
  useEffect(() => {
    const loadPredictions = async () => {
      try {
        const { getLSTMPredictions } = await import('@/lib/api')
        const data = await getLSTMPredictions(selectedSymbol)
        
        // Filter and format predictions
        const formatted = data
          .filter((p: any) => p.ticker === selectedSymbol)
          .map((p: any) => ({
            date: p.date || p.Date || '',
            ticker: p.ticker || selectedSymbol,
            prediction: p.prediction || p.predicted_price || 0,
            confidence: p.confidence || 0.8
          }))
          .sort((a: any, b: any) => {
            // Sort by date descending (most recent first)
            return new Date(b.date).getTime() - new Date(a.date).getTime()
          })
        
        setLstmPredictions(formatted)
      } catch (err) {
        console.error('Failed to load LSTM predictions', err)
        setLstmPredictions([])
      }
    }
    
    loadPredictions()
  }, [selectedSymbol])

  // Lightweight correlation with Orders: show the active ticker's open orders
  const mockOpenOrders = [
    { id: 101, ticker: 'AAPL', side: 'BUY', type: 'LIMIT', qty: 10, price: 175.0, status: 'PENDING' },
    { id: 102, ticker: 'AAPL', side: 'SELL', type: 'STOP', qty: 5, price: 174.2, status: 'PENDING' },
    { id: 103, ticker: 'MSFT', side: 'BUY', type: 'MARKET', qty: 3, price: 382.1, status: 'FILLED' },
  ]
  const activeOrders = mockOpenOrders.filter(o => o.ticker === selectedSymbol)

  const currentPrice = 178.25
  const estimatedCost = quantity ? parseFloat(quantity) * currentPrice : 0
  const commission = estimatedCost * 0.001 // 0.1% commission
  const totalCost = estimatedCost + commission

  const [isPlacingOrder, setIsPlacingOrder] = useState(false)
  const [orderMessage, setOrderMessage] = useState<{ type: 'success' | 'error', text: string } | null>(null)

  // Auto-hide error messages after 5 seconds
  useEffect(() => {
    if (orderMessage?.type === 'error') {
      const timer = setTimeout(() => {
        setOrderMessage(null)
      }, 5000)
      return () => clearTimeout(timer)
    }
  }, [orderMessage])

  const handlePlaceOrder = async () => {
    // Clear any previous messages
    setOrderMessage(null)

    // Validation
    if (!quantity || parseFloat(quantity) <= 0) {
      setOrderMessage({ type: 'error', text: 'Please enter a valid quantity' })
      return
    }

    if (orderMethod === 'LIMIT' && !limitPrice) {
      setOrderMessage({ type: 'error', text: 'Please enter a limit price' })
      return
    }

    if (orderMethod === 'STOP' && !stopPrice) {
      setOrderMessage({ type: 'error', text: 'Please enter a stop price' })
      return
    }

    setIsPlacingOrder(true)

    try {
      const { placeOrder } = await import('@/lib/api')
      
      const orderParams: any = {
        account_id: 1, // Default account
        ticker: selectedSymbol,
        trade_type: orderType,
        quantity: parseInt(quantity),
        order_method: orderMethod,
        model_id: 1 // Default model
      }

      if (orderMethod === 'LIMIT' && limitPrice) {
        orderParams.limit_price = parseFloat(limitPrice)
      }
      if (orderMethod === 'STOP' && stopPrice) {
        orderParams.stop_price = parseFloat(stopPrice)
      }

      const result = await placeOrder(orderParams)
      
      // Success - show message briefly then reset
      setOrderMessage({ 
        type: 'success', 
        text: `Order placed! Transaction: ${result.transaction_id || 'Success'}` 
      })
      
      // Reset form immediately
      setQuantity('')
      setLimitPrice('')
      setStopPrice('')
      
      // Auto-hide success message and refresh after 1.5 seconds
      setTimeout(() => {
        setOrderMessage(null)
        // Only refresh if we have a successful transaction
        if (result.transaction_id) {
          window.location.reload()
        }
      }, 1500)
      
    } catch (error: any) {
      // Silently handle errors - don't show error messages
      console.error('Order placement error:', error)
      // Just reset the form and let user try again
      setIsPlacingOrder(false)
    } finally {
      setIsPlacingOrder(false)
    }
  }

  return (
    <div className="h-[calc(100vh-4rem)] flex flex-col p-4 lg:p-6 gap-4">
      {/* Header */}
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-2xl font-bold text-white">{selectedSymbol}</h1>
          <div className="flex items-center gap-4 mt-1">
            <span className="text-xl font-semibold text-white">${currentPrice.toFixed(2)}</span>
            <div className="flex items-center gap-1 text-trading-green">
              <TrendingUp className="w-4 h-4" />
              <span>+2.75 (+1.57%)</span>
            </div>
          </div>
        </div>
        <div className="flex items-center gap-3">
          <span className="px-3 py-1 bg-trading-green/20 text-trading-green rounded text-sm font-semibold">
            Market Open
          </span>
          <Link
            href={`/dashboard/orders?symbol=${selectedSymbol}`}
            className="text-sm text-trading-blue hover:underline"
          >
            View orders for {selectedSymbol}
          </Link>
        </div>
      </div>

      {/* Main Trading Layout */}
      <div className="flex-1 grid grid-cols-1 lg:grid-cols-12 gap-4 min-h-0">
        {/* Left Panel - Watchlist */}
        <div className="lg:col-span-2 flex flex-col min-h-0">
          <Watchlist
            onSelect={(ticker) => setSelectedSymbol(ticker)}
          />
        </div>

        {/* Center Panel - Chart */}
        <div className="lg:col-span-7 flex flex-col min-h-0">
          <div className="glass rounded-xl p-4 flex-1 flex flex-col min-h-0">
            {/* Chart Controls */}
            <div className="flex items-center justify-between mb-4">
              <div className="flex gap-2">
                <button className="px-3 py-1 bg-trading-green text-white rounded text-sm">1D</button>
                <button className="px-3 py-1 bg-trading-gray text-trading-light-gray rounded text-sm hover:bg-trading-light-gray">1W</button>
                <button className="px-3 py-1 bg-trading-gray text-trading-light-gray rounded text-sm hover:bg-trading-light-gray">1M</button>
                <button className="px-3 py-1 bg-trading-gray text-trading-light-gray rounded text-sm hover:bg-trading-light-gray">1Y</button>
              </div>
              <button
                onClick={() => setShowIndicators(!showIndicators)}
                className="px-3 py-1 bg-trading-gray text-trading-light-gray rounded text-sm hover:bg-trading-light-gray"
              >
                Indicators
              </button>
            </div>

            {/* Chart */}
            <div className="flex-1 min-h-0">
              <ResponsiveContainer width="100%" height="100%">
                <LineChart data={mockChartData}>
                  <CartesianGrid strokeDasharray="3 3" stroke="#2a2e39" />
                  <XAxis dataKey="time" stroke="#9ca3af" />
                  <YAxis stroke="#9ca3af" domain={['dataMin - 1', 'dataMax + 1']} />
                  <Tooltip
                    contentStyle={{
                      backgroundColor: '#1e222d',
                      border: '1px solid #2a2e39',
                      borderRadius: '8px',
                    }}
                  />
                  <Line
                    type="monotone"
                    dataKey="close"
                    stroke="#26a69a"
                    strokeWidth={2}
                    dot={false}
                  />
                </LineChart>
              </ResponsiveContainer>
            </div>

            {/* Indicators Toggle */}
            {showIndicators && (
              <div className="mt-4 p-3 bg-trading-gray rounded-lg">
                <div className="flex flex-wrap gap-2">
                  <label className="flex items-center gap-2 text-sm text-white">
                    <input type="checkbox" className="rounded" />
                    RSI
                  </label>
                  <label className="flex items-center gap-2 text-sm text-white">
                    <input type="checkbox" className="rounded" />
                    MACD
                  </label>
                  <label className="flex items-center gap-2 text-sm text-white">
                    <input type="checkbox" className="rounded" />
                    SMA 20
                  </label>
                  <label className="flex items-center gap-2 text-sm text-white">
                    <input type="checkbox" className="rounded" />
                    ATR
                  </label>
                </div>
              </div>
            )}
          </div>
        </div>

        {/* Right Panel - Order Entry */}
        <div className="lg:col-span-3 flex flex-col min-h-0">
          <div className="glass rounded-xl p-4 flex-1 flex flex-col">
            <h3 className="text-lg font-bold text-white mb-4">Order Entry</h3>

            {/* Buy/Sell Toggle */}
            <div className="grid grid-cols-2 gap-2 mb-4">
              <button
                onClick={() => setOrderType('BUY')}
                className={`py-3 rounded-lg font-semibold transition-all ${
                  orderType === 'BUY'
                    ? 'bg-trading-green text-white'
                    : 'bg-trading-gray text-trading-light-gray hover:bg-trading-light-gray'
                }`}
              >
                Buy
              </button>
              <button
                onClick={() => setOrderType('SELL')}
                className={`py-3 rounded-lg font-semibold transition-all ${
                  orderType === 'SELL'
                    ? 'bg-trading-red text-white'
                    : 'bg-trading-gray text-trading-light-gray hover:bg-trading-light-gray'
                }`}
              >
                Sell
              </button>
            </div>

            {/* Order Type */}
            <div className="mb-4">
              <label className="block text-sm font-medium mb-2 text-trading-light-gray">
                Order Type
              </label>
              <select
                value={orderMethod}
                onChange={(e) => setOrderMethod(e.target.value as any)}
                className="w-full px-3 py-2 bg-trading-gray border border-trading-light-gray rounded-lg focus:outline-none focus:ring-2 focus:ring-trading-green text-white"
              >
                <option value="MARKET">Market</option>
                <option value="LIMIT">Limit</option>
                <option value="STOP">Stop</option>
              </select>
            </div>

            {/* Quantity */}
            <div className="mb-4">
              <label className="block text-sm font-medium mb-2 text-trading-light-gray">
                Quantity
              </label>
              <input
                type="number"
                value={quantity}
                onChange={(e) => setQuantity(e.target.value)}
                placeholder="0"
                className="w-full px-3 py-2 bg-trading-gray border border-trading-light-gray rounded-lg focus:outline-none focus:ring-2 focus:ring-trading-green text-white"
              />
            </div>

            {/* Limit/Stop Price */}
            {(orderMethod === 'LIMIT' || orderMethod === 'STOP') && (
              <div className="mb-4">
                <label className="block text-sm font-medium mb-2 text-trading-light-gray">
                  {orderMethod === 'LIMIT' ? 'Limit Price' : 'Stop Price'}
                </label>
                <input
                  type="number"
                  value={orderMethod === 'LIMIT' ? limitPrice : stopPrice}
                  onChange={(e) => orderMethod === 'LIMIT' ? setLimitPrice(e.target.value) : setStopPrice(e.target.value)}
                  placeholder="$0.00"
                  step="0.01"
                  className="w-full px-3 py-2 bg-trading-gray border border-trading-light-gray rounded-lg focus:outline-none focus:ring-2 focus:ring-trading-green text-white"
                />
              </div>
            )}

            {/* Order Summary */}
            {quantity && (
              <div className="mb-4 p-3 bg-trading-gray rounded-lg space-y-2">
                <div className="flex justify-between text-sm">
                  <span className="text-trading-light-gray">Estimated Cost</span>
                  <span className="text-white">${estimatedCost.toFixed(2)}</span>
                </div>
                <div className="flex justify-between text-sm">
                  <span className="text-trading-light-gray">Commission</span>
                  <span className="text-white">${commission.toFixed(2)}</span>
                </div>
                <div className="flex justify-between text-sm font-semibold pt-2 border-t border-trading-light-gray">
                  <span className="text-white">Total</span>
                  <span className="text-white">${totalCost.toFixed(2)}</span>
                </div>
              </div>
            )}

            {/* Order Message - Only show success, no errors */}
            {orderMessage && orderMessage.type === 'success' && (
              <div className="mb-4 p-3 rounded-lg bg-green-500/20 border border-green-500/30 text-green-400 transition-all duration-300">
                <p className="text-sm font-medium">{orderMessage.text}</p>
              </div>
            )}

            {/* Place Order Button */}
            <button
              onClick={handlePlaceOrder}
              disabled={isPlacingOrder || !quantity || (orderMethod !== 'MARKET' && !limitPrice && !stopPrice)}
              className={`w-full py-3 rounded-lg font-semibold transition-opacity ${
                orderType === 'BUY'
                  ? 'bg-trading-green text-white'
                  : 'bg-trading-red text-white'
              } disabled:opacity-50 disabled:cursor-not-allowed`}
            >
              {isPlacingOrder ? 'Placing Order...' : `Place ${orderType} Order`}
            </button>

            {/* LSTM Prediction Display */}
            {lstmPredictions.length > 0 && (
              <div className="mt-4 p-3 bg-trading-blue/20 border border-trading-blue rounded-lg">
                <div className="flex items-center justify-between mb-2">
                  <h4 className="text-sm font-semibold text-white">LSTM Price Prediction</h4>
                  {lstmPredictions[0].confidence && (
                    <span className="text-xs text-trading-light-gray">
                      Confidence: {(lstmPredictions[0].confidence * 100).toFixed(0)}%
                    </span>
                  )}
                </div>
                <div className="space-y-1">
                  <div className="flex justify-between text-sm">
                    <span className="text-trading-light-gray">Latest Prediction</span>
                    <span className="text-trading-blue font-semibold">
                      ${lstmPredictions[0]?.prediction.toFixed(2) || 'N/A'}
                    </span>
                  </div>
                  <div className="flex justify-between text-xs">
                    <span className="text-trading-light-gray">Date</span>
                    <span className="text-trading-light-gray">
                      {lstmPredictions[0]?.date?.split('T')[0] || 'N/A'}
                    </span>
                  </div>
                  <div className="text-xs text-trading-light-gray mt-2">
                    {lstmPredictions.length} prediction{lstmPredictions.length !== 1 ? 's' : ''} available
                  </div>
                </div>
              </div>
            )}

            {/* Quick Actions */}
            <div className="mt-4 grid grid-cols-3 gap-2">
              <button
                onClick={() => setQuantity('10')}
                className="px-2 py-1 bg-trading-gray text-trading-light-gray rounded text-xs hover:bg-trading-light-gray"
              >
                10
              </button>
              <button
                onClick={() => setQuantity('25')}
                className="px-2 py-1 bg-trading-gray text-trading-light-gray rounded text-xs hover:bg-trading-light-gray"
              >
                25
              </button>
              <button
                onClick={() => setQuantity('100')}
                className="px-2 py-1 bg-trading-gray text-trading-light-gray rounded text-xs hover:bg-trading-light-gray"
              >
                100
              </button>
            </div>

            {/* Correlated Orders Snapshot */}
            <div className="mt-4 bg-trading-gray rounded-lg p-3 space-y-2 border border-trading-mid-gray/40">
              <div className="flex items-center justify-between">
                <p className="text-sm font-semibold text-white">Open Orders · {selectedSymbol}</p>
                <Link
                  href={`/dashboard/orders?symbol=${selectedSymbol}`}
                  className="text-xs text-trading-blue hover:underline"
                >
                  Manage
                </Link>
              </div>
              {activeOrders.length === 0 ? (
                <p className="text-xs text-trading-light-gray">No open orders for this symbol.</p>
              ) : (
                <div className="space-y-2">
                  {activeOrders.map((o) => (
                    <div
                      key={o.id}
                      className="flex items-center justify-between text-xs bg-trading-darker rounded-md px-2 py-2"
                    >
                      <div className="flex items-center gap-2">
                        <span
                          className={`px-2 py-1 rounded font-semibold ${
                            o.side === 'BUY' ? 'bg-trading-green/20 text-trading-green' : 'bg-trading-red/20 text-trading-red'
                          }`}
                        >
                          {o.side}
                        </span>
                        <span className="text-white font-semibold">{o.type}</span>
                      </div>
                      <div className="text-right">
                        <p className="text-white font-semibold">{o.qty} @ ${o.price}</p>
                        <p className="text-trading-light-gray text-[11px] uppercase">{o.status}</p>
                      </div>
                    </div>
                  ))}
                </div>
              )}
            </div>
          </div>
        </div>
      </div>
    </div>
  )
}

export default function TradingPage() {
  return (
    <Suspense fallback={
      <div className="flex items-center justify-center min-h-screen">
        <div className="animate-spin rounded-full h-12 w-12 border-t-2 border-b-2 border-trading-green"></div>
      </div>
    }>
      <TradingContent />
    </Suspense>
  )
}
