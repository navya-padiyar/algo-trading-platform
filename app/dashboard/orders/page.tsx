'use client'

import { useState } from 'react'
import { useSearchParams } from 'next/navigation'
import { Clock, CheckCircle, XCircle, X } from 'lucide-react'

// Mock orders data
const mockOrders = [
  {
    id: 1,
    ticker: 'AAPL',
    type: 'BUY',
    orderType: 'LIMIT',
    quantity: 10,
    price: 175.50,
    limitPrice: 175.00,
    status: 'PENDING',
    timestamp: '2024-01-15 10:30:00',
  },
  {
    id: 2,
    ticker: 'MSFT',
    type: 'SELL',
    orderType: 'MARKET',
    quantity: 5,
    price: 380.25,
    status: 'FILLED',
    timestamp: '2024-01-15 11:15:00',
  },
  {
    id: 3,
    ticker: 'GOOGL',
    type: 'BUY',
    orderType: 'STOP',
    quantity: 8,
    price: 142.80,
    stopPrice: 143.00,
    status: 'CANCELLED',
    timestamp: '2024-01-15 14:20:00',
  },
  {
    id: 4,
    ticker: 'TSLA',
    type: 'BUY',
    orderType: 'MARKET',
    quantity: 15,
    price: 248.50,
    status: 'FILLED',
    timestamp: '2024-01-14 09:45:00',
  },
]

export default function OrdersPage() {
  const searchParams = useSearchParams()
  const symbolParam = searchParams?.get('symbol') || ''

  const [filterStatus, setFilterStatus] = useState<'ALL' | 'PENDING' | 'FILLED' | 'CANCELLED'>('ALL')
  const [filterSymbol, setFilterSymbol] = useState<string>(symbolParam.toUpperCase())

  const filteredOrders = mockOrders.filter((order) => {
    const statusOk = filterStatus === 'ALL' || order.status === filterStatus
    const symbolOk = filterSymbol ? order.ticker.toUpperCase().includes(filterSymbol) : true
    return statusOk && symbolOk
  })

  const handleCancel = (orderId: number) => {
    // TODO: Implement cancel order
    alert(`Order ${orderId} cancelled`)
  }

  const getStatusIcon = (status: string) => {
    switch (status) {
      case 'PENDING':
        return <Clock className="w-4 h-4 text-trading-yellow" />
      case 'FILLED':
        return <CheckCircle className="w-4 h-4 text-trading-green" />
      case 'CANCELLED':
        return <XCircle className="w-4 h-4 text-trading-red" />
      default:
        return null
    }
  }

  return (
    <div className="p-4 lg:p-8 space-y-6">
      {/* Header */}
      <div>
        <h1 className="text-3xl font-bold text-white mb-2">Orders</h1>
        <p className="text-trading-light-gray">
          Manage your pending and executed orders
        </p>
        {filterSymbol && (
          <p className="text-sm text-trading-mid-gray mt-1">
            Filtered by symbol: <span className="font-semibold text-white">{filterSymbol}</span>
          </p>
        )}
      </div>

      {/* Status & Symbol Filter */}
      <div className="glass rounded-xl p-4">
        <div className="flex flex-col md:flex-row gap-3 md:items-center md:justify-between">
          <div className="flex gap-2 flex-wrap">
            {(['ALL', 'PENDING', 'FILLED', 'CANCELLED'] as const).map((status) => (
              <button
                key={status}
                onClick={() => setFilterStatus(status)}
                className={`px-4 py-2 rounded-lg font-medium transition-all ${
                  filterStatus === status
                    ? status === 'PENDING'
                      ? 'bg-trading-yellow text-white'
                      : status === 'FILLED'
                      ? 'bg-trading-green text-white'
                      : status === 'CANCELLED'
                      ? 'bg-trading-red text-white'
                      : 'bg-trading-blue text-white'
                    : 'bg-trading-gray text-trading-mid-gray hover:bg-trading-light-gray'
                }`}
              >
                {status}
              </button>
            ))}
          </div>
          <div className="flex items-center gap-2">
            <input
              type="text"
              placeholder="Symbol filter (e.g., AAPL)"
              value={filterSymbol}
              onChange={(e) => setFilterSymbol(e.target.value.toUpperCase())}
              className="px-3 py-2 bg-trading-gray border border-trading-mid-gray rounded-lg text-sm text-white placeholder-trading-mid-gray focus:outline-none focus:ring-2 focus:ring-trading-green"
            />
            <button
              onClick={() => setFilterSymbol('')}
              className="px-3 py-2 bg-trading-darker text-trading-light-gray rounded-lg text-sm hover:bg-trading-gray"
            >
              Clear
            </button>
          </div>
        </div>
      </div>

      {/* Orders Table */}
      <div className="glass rounded-xl overflow-hidden">
        <div className="overflow-x-auto">
          <table className="w-full">
            <thead className="bg-trading-gray border-b border-trading-light-gray">
              <tr>
                <th className="px-6 py-4 text-left text-sm font-semibold text-trading-light-gray">
                  Status
                </th>
                <th className="px-6 py-4 text-left text-sm font-semibold text-trading-light-gray">
                  Symbol
                </th>
                <th className="px-6 py-4 text-left text-sm font-semibold text-trading-light-gray">
                  Type
                </th>
                <th className="px-6 py-4 text-left text-sm font-semibold text-trading-light-gray">
                  Order Type
                </th>
                <th className="px-6 py-4 text-left text-sm font-semibold text-trading-light-gray">
                  Quantity
                </th>
                <th className="px-6 py-4 text-left text-sm font-semibold text-trading-light-gray">
                  Price
                </th>
                <th className="px-6 py-4 text-left text-sm font-semibold text-trading-light-gray">
                  Limit/Stop
                </th>
                <th className="px-6 py-4 text-left text-sm font-semibold text-trading-light-gray">
                  Timestamp
                </th>
                <th className="px-6 py-4 text-left text-sm font-semibold text-trading-light-gray">
                  Action
                </th>
              </tr>
            </thead>
            <tbody>
              {filteredOrders.map((order) => (
                <tr
                  key={order.id}
                  className="border-b border-trading-light-gray hover:bg-trading-gray transition-colors"
                >
                  <td className="px-6 py-4">
                    <div className="flex items-center gap-2">
                      {getStatusIcon(order.status)}
                      <span className="text-sm font-medium text-white">{order.status}</span>
                    </div>
                  </td>
                  <td className="px-6 py-4">
                    <span className="font-semibold text-white">{order.ticker}</span>
                  </td>
                  <td className="px-6 py-4">
                    <span
                      className={`font-medium ${
                        order.type === 'BUY' ? 'text-trading-green' : 'text-trading-red'
                      }`}
                    >
                      {order.type}
                    </span>
                  </td>
                  <td className="px-6 py-4">
                    <span className="px-2 py-1 bg-trading-blue/20 text-trading-blue rounded text-xs">
                      {order.orderType}
                    </span>
                  </td>
                  <td className="px-6 py-4 text-white">{order.quantity}</td>
                  <td className="px-6 py-4 text-white">
                    ${order.price.toFixed(2)}
                  </td>
                  <td className="px-6 py-4 text-white">
                    {order.limitPrice && `$${order.limitPrice.toFixed(2)}`}
                    {order.stopPrice && `$${order.stopPrice.toFixed(2)}`}
                    {!order.limitPrice && !order.stopPrice && '-'}
                  </td>
                  <td className="px-6 py-4 text-trading-light-gray text-sm">
                    {order.timestamp}
                  </td>
                  <td className="px-6 py-4">
                    {order.status === 'PENDING' && (
                      <button
                        onClick={() => handleCancel(order.id)}
                        className="p-2 hover:bg-trading-red/20 rounded transition-colors"
                      >
                        <X className="w-4 h-4 text-trading-red" />
                      </button>
                    )}
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>

        {filteredOrders.length === 0 && (
          <div className="p-12 text-center">
            <p className="text-trading-light-gray">No orders found</p>
          </div>
        )}
      </div>

      {/* Summary Stats */}
      <div className="grid grid-cols-1 md:grid-cols-4 gap-4">
        <div className="glass rounded-xl p-6">
          <p className="text-sm text-trading-light-gray mb-2">Total Orders</p>
          <p className="text-2xl font-bold text-white">{mockOrders.length}</p>
        </div>
        <div className="glass rounded-xl p-6">
          <p className="text-sm text-trading-light-gray mb-2">Pending</p>
          <p className="text-2xl font-bold text-trading-yellow">
            {mockOrders.filter(o => o.status === 'PENDING').length}
          </p>
        </div>
        <div className="glass rounded-xl p-6">
          <p className="text-sm text-trading-light-gray mb-2">Filled</p>
          <p className="text-2xl font-bold text-trading-green">
            {mockOrders.filter(o => o.status === 'FILLED').length}
          </p>
        </div>
        <div className="glass rounded-xl p-6">
          <p className="text-sm text-trading-light-gray mb-2">Cancelled</p>
          <p className="text-2xl font-bold text-trading-red">
            {mockOrders.filter(o => o.status === 'CANCELLED').length}
          </p>
        </div>
      </div>
    </div>
  )
}

