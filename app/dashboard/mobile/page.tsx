'use client'

import { useEffect, useState } from 'react'
import { useAuth } from '@/contexts/AuthContext'
import { useRouter } from 'next/navigation'
import { 
  TrendingUp, TrendingDown, DollarSign, Wallet, 
  ArrowDown, ArrowUp, Clock, Briefcase, PieChart
} from 'lucide-react'
import { getAccountBalance, getMarketPrices, getPositions, getRecentTransactions, depositFunds, withdrawFunds } from '@/lib/api'
import { PieChart as RechartsPieChart, Pie, Cell, ResponsiveContainer, Tooltip, Legend } from 'recharts'

export default function MobileDashboardPage() {
  const { user, loading } = useAuth()
  const router = useRouter()
  const [balance, setBalance] = useState(10000.0)
  const [marketStocks, setMarketStocks] = useState<any[]>([])
  const [positions, setPositions] = useState<any[]>([])
  const [transactions, setTransactions] = useState<any[]>([])
  const [isLoading, setIsLoading] = useState(true)
  const [showDepositModal, setShowDepositModal] = useState(false)
  const [showWithdrawModal, setShowWithdrawModal] = useState(false)
  const [depositAmount, setDepositAmount] = useState('')
  const [withdrawAmount, setWithdrawAmount] = useState('')

  useEffect(() => {
    if (!loading && !user) {
      router.push('/login')
    }
  }, [user, loading, router])

  useEffect(() => {
    const loadData = async () => {
      try {
        const [balanceData, marketData, positionsData, transactionsData] = await Promise.all([
          getAccountBalance(1),
          getMarketPrices(),
          getPositions(1),
          getRecentTransactions(1, 10)
        ])

        if (balanceData) setBalance(balanceData.current_balance || 10000.0)
        if (marketData) setMarketStocks(marketData)
        if (positionsData) setPositions(positionsData)
        if (transactionsData) setTransactions(transactionsData)
      } catch (error) {
        console.error('Error loading data:', error)
      } finally {
        setIsLoading(false)
      }
    }

    if (user) {
      loadData()
      // Refresh every 5 seconds
      const interval = setInterval(loadData, 5000)
      return () => clearInterval(interval)
    }
  }, [user])

  const handleDeposit = async () => {
    try {
      const amount = parseFloat(depositAmount)
      if (isNaN(amount) || amount <= 0) {
        alert('Please enter a valid amount')
        return
      }
      const result = await depositFunds(1, amount)
      setBalance(result.new_balance)
      setShowDepositModal(false)
      setDepositAmount('')
      alert('Deposit successful!')
    } catch (error: any) {
      alert(error.message || 'Deposit failed')
    }
  }

  const handleWithdraw = async () => {
    try {
      const amount = parseFloat(withdrawAmount)
      if (isNaN(amount) || amount <= 0) {
        alert('Please enter a valid amount')
        return
      }
      if (amount > balance) {
        alert('Insufficient balance')
        return
      }
      const result = await withdrawFunds(1, amount)
      setBalance(result.new_balance)
      setShowWithdrawModal(false)
      setWithdrawAmount('')
      alert('Withdrawal successful!')
    } catch (error: any) {
      alert(error.message || 'Withdrawal failed')
    }
  }

  // Calculate portfolio metrics
  const totalValue = positions.reduce((sum, p) => sum + (p.value || 0), 0)
  const totalPnL = positions.reduce((sum, p) => sum + (p.unrealized_pnl || 0), 0)
  const totalEarnings = totalPnL
  const avgReturn = totalValue > 0 ? (totalPnL / totalValue) * 100 : 0

  // Calculate bought/sold/net
  const bought = transactions
    .filter(t => t.trade_type === 'BUY')
    .reduce((sum, t) => sum + parseFloat(t.total_value || 0), 0)
  const sold = transactions
    .filter(t => t.trade_type === 'SELL')
    .reduce((sum, t) => sum + parseFloat(t.total_value || 0), 0)
  const net = sold - bought

  // Portfolio distribution for pie chart
  const portfolioDistribution = positions.map(p => ({
    name: p.ticker,
    value: p.value || 0,
    percentage: totalValue > 0 ? ((p.value || 0) / totalValue) * 100 : 0
  }))

  const COLORS = ['#26a69a', '#42a5f5', '#66bb6a', '#ef5350', '#ffa726']

  if (loading || isLoading) {
    return (
      <div className="flex items-center justify-center min-h-screen bg-trading-dark">
        <div className="animate-spin rounded-full h-12 w-12 border-t-2 border-b-2 border-trading-green"></div>
      </div>
    )
  }

  return (
    <div className="min-h-screen bg-trading-dark text-white pb-20">
      {/* Header */}
      <div className="bg-trading-gray border-b border-trading-light-gray p-4 flex items-center justify-between">
        <div className="flex items-center gap-2">
          <div className="w-8 h-8 bg-gradient-to-br from-trading-green to-trading-blue rounded-lg flex items-center justify-center">
            <TrendingUp className="w-5 h-5 text-white" />
          </div>
          <span className="font-bold text-lg">TradePulse Pro</span>
        </div>
        <ArrowUp className="w-5 h-5 text-trading-light-gray" />
      </div>

      {/* Balance Section */}
      <div className="p-4 space-y-4">
        <div className="bg-trading-gray rounded-xl p-6">
          <p className="text-trading-light-gray text-sm mb-2">USD Trading Balance</p>
          <p className="text-4xl font-bold">${balance.toLocaleString('en-US', { minimumFractionDigits: 2, maximumFractionDigits: 2 })}</p>
          <div className="flex gap-3 mt-4">
            <button
              onClick={() => setShowDepositModal(true)}
              className="flex-1 bg-trading-green text-white py-3 rounded-lg font-semibold flex items-center justify-center gap-2"
            >
              <ArrowDown className="w-4 h-4" />
              Deposit
            </button>
            <button
              onClick={() => setShowWithdrawModal(true)}
              className="flex-1 bg-trading-red text-white py-3 rounded-lg font-semibold flex items-center justify-center gap-2"
            >
              <ArrowUp className="w-4 h-4" />
              Withdraw
            </button>
          </div>
        </div>

        {/* Portfolio Holdings Summary */}
        <div className="bg-trading-gray rounded-xl p-6">
          <div className="flex items-center gap-2 mb-4">
            <Briefcase className="w-5 h-5 text-trading-green" />
            <h2 className="text-xl font-bold">Portfolio Holdings</h2>
          </div>
          <div className="grid grid-cols-2 gap-4">
            <div>
              <p className="text-trading-light-gray text-sm">Total Value</p>
              <p className="text-2xl font-bold">${totalValue.toFixed(2)}</p>
            </div>
            <div>
              <p className="text-trading-light-gray text-sm">Total P/L</p>
              <p className={`text-2xl font-bold ${totalPnL >= 0 ? 'text-trading-green' : 'text-trading-red'}`}>
                {totalPnL >= 0 ? '+' : ''}{totalPnL.toFixed(2)}
              </p>
            </div>
            <div>
              <p className="text-trading-light-gray text-sm">Total Earnings</p>
              <p className={`text-2xl font-bold ${totalEarnings >= 0 ? 'text-trading-green' : 'text-trading-red'}`}>
                ${totalEarnings >= 0 ? '+' : ''}{totalEarnings.toFixed(2)}
              </p>
            </div>
            <div>
              <p className="text-trading-light-gray text-sm">% Avg Return</p>
              <p className={`text-2xl font-bold ${avgReturn >= 0 ? 'text-trading-green' : 'text-trading-red'}`}>
                {avgReturn >= 0 ? '+' : ''}{avgReturn.toFixed(2)}%
              </p>
            </div>
          </div>
        </div>

        {/* Portfolio Distribution */}
        {positions.length > 0 && (
          <div className="bg-trading-gray rounded-xl p-6">
            <div className="flex items-center gap-2 mb-4">
              <PieChart className="w-5 h-5 text-trading-green" />
              <h2 className="text-xl font-bold">Portfolio Distribution</h2>
            </div>
            <div className="flex items-center gap-6">
              <div className="w-32 h-32">
                <ResponsiveContainer width="100%" height="100%">
                  <RechartsPieChart>
                    <Pie
                      data={portfolioDistribution}
                      cx="50%"
                      cy="50%"
                      innerRadius={30}
                      outerRadius={50}
                      dataKey="value"
                    >
                      {portfolioDistribution.map((entry, index) => (
                        <Cell key={`cell-${index}`} fill={COLORS[index % COLORS.length]} />
                      ))}
                    </Pie>
                    <Tooltip />
                  </RechartsPieChart>
                </ResponsiveContainer>
              </div>
              <div className="flex-1 space-y-2">
                {portfolioDistribution.map((item, index) => (
                  <div key={item.name} className="flex items-center gap-2">
                    <div 
                      className="w-4 h-4 rounded" 
                      style={{ backgroundColor: COLORS[index % COLORS.length] }}
                    />
                    <span className="text-sm">{item.name} {item.percentage.toFixed(1)}%</span>
                  </div>
                ))}
              </div>
            </div>
          </div>
        )}

        {/* Recent Transactions */}
        <div className="bg-trading-gray rounded-xl p-6">
          <div className="flex items-center gap-2 mb-4">
            <Clock className="w-5 h-5 text-trading-green" />
            <h2 className="text-xl font-bold">Recent Transactions</h2>
          </div>
          
          {/* Summary Cards */}
          <div className="grid grid-cols-3 gap-2 mb-4">
            <div className="bg-trading-green/20 rounded-lg p-3 text-center">
              <p className="text-xs text-trading-light-gray mb-1">Bought</p>
              <p className="text-lg font-bold text-trading-green">${bought.toFixed(2)}</p>
            </div>
            <div className="bg-trading-red/20 rounded-lg p-3 text-center">
              <p className="text-xs text-trading-light-gray mb-1">Sold</p>
              <p className="text-lg font-bold text-trading-red">${sold.toFixed(2)}</p>
            </div>
            <div className={`rounded-lg p-3 text-center ${net >= 0 ? 'bg-trading-green/20' : 'bg-trading-red/20'}`}>
              <p className="text-xs text-trading-light-gray mb-1">Net</p>
              <p className={`text-lg font-bold ${net >= 0 ? 'text-trading-green' : 'text-trading-red'}`}>
                ${net >= 0 ? '+' : ''}{net.toFixed(2)}
              </p>
            </div>
          </div>

          {/* Transactions List */}
          <div className="space-y-2">
            {transactions.slice(0, 5).map((tx) => (
              <div key={tx.transaction_id} className="flex items-center justify-between p-3 bg-trading-darker rounded-lg">
                <div className="flex items-center gap-3">
                  <div className={`w-8 h-8 rounded-full flex items-center justify-center ${
                    tx.trade_type === 'BUY' ? 'bg-trading-green/20' : 'bg-trading-red/20'
                  }`}>
                    {tx.trade_type === 'BUY' ? (
                      <TrendingUp className="w-4 h-4 text-trading-green" />
                    ) : (
                      <TrendingDown className="w-4 h-4 text-trading-red" />
                    )}
                  </div>
                  <div>
                    <p className="font-semibold">
                      {tx.trade_type === 'BUY' ? 'Bought' : 'Sold'} {tx.quantity} {tx.ticker}
                    </p>
                    <p className="text-xs text-trading-light-gray">
                      @ ${parseFloat(tx.price).toFixed(2)}/share
                    </p>
                  </div>
                </div>
                <div className="text-right">
                  <p className={`font-semibold ${tx.trade_type === 'BUY' ? 'text-trading-red' : 'text-trading-green'}`}>
                    {tx.trade_type === 'BUY' ? '-' : '+'}${parseFloat(tx.total_value).toFixed(2)}
                  </p>
                  <p className="text-xs text-trading-light-gray">
                    {(() => {
                      const date = new Date(tx.timestamp)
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
                    })()}
                  </p>
                </div>
              </div>
            ))}
          </div>
        </div>

        {/* Market Overview */}
        <div className="bg-trading-gray rounded-xl p-6">
          <div className="flex items-center justify-between mb-4">
            <h2 className="text-xl font-bold">Market Overview</h2>
            <span className="text-sm text-trading-light-gray">{marketStocks.length} Stocks</span>
          </div>
          <div className="grid grid-cols-2 gap-3">
            {marketStocks.slice(0, 4).map((stock) => (
              <div
                key={stock.ticker}
                className={`p-4 rounded-lg border ${
                  stock.change >= 0 
                    ? 'border-trading-green/30 bg-trading-green/5' 
                    : 'border-trading-red/30 bg-trading-red/5'
                }`}
              >
                <p className="font-bold text-lg">{stock.ticker}</p>
                <p className="text-xs text-trading-light-gray mb-2">{stock.company_name || stock.ticker}</p>
                <p className="text-xl font-bold mb-1">${stock.price?.toFixed(2) || '0.00'}</p>
                <div className="flex items-center gap-1">
                  {stock.change >= 0 ? (
                    <TrendingUp className="w-4 h-4 text-trading-green" />
                  ) : (
                    <TrendingDown className="w-4 h-4 text-trading-red" />
                  )}
                  <span className={`text-sm font-semibold ${
                    stock.change >= 0 ? 'text-trading-green' : 'text-trading-red'
                  }`}>
                    {stock.change >= 0 ? '+' : ''}{stock.change?.toFixed(2) || '0.00'} 
                    ({stock.change_percent >= 0 ? '+' : ''}{stock.change_percent?.toFixed(2) || '0.00'}%)
                  </span>
                </div>
              </div>
            ))}
          </div>
        </div>
      </div>

      {/* Deposit Modal */}
      {showDepositModal && (
        <div className="fixed inset-0 bg-black/50 flex items-center justify-center z-50 p-4">
          <div className="bg-trading-gray rounded-xl p-6 w-full max-w-sm">
            <h3 className="text-xl font-bold mb-4">Deposit Funds</h3>
            <input
              type="number"
              value={depositAmount}
              onChange={(e) => setDepositAmount(e.target.value)}
              placeholder="Enter amount"
              className="w-full px-4 py-3 bg-trading-darker border border-trading-light-gray rounded-lg text-white mb-4"
            />
            <div className="flex gap-3">
              <button
                onClick={() => setShowDepositModal(false)}
                className="flex-1 py-3 bg-trading-darker rounded-lg font-semibold"
              >
                Cancel
              </button>
              <button
                onClick={handleDeposit}
                className="flex-1 py-3 bg-trading-green rounded-lg font-semibold text-white"
              >
                Deposit
              </button>
            </div>
          </div>
        </div>
      )}

      {/* Withdraw Modal */}
      {showWithdrawModal && (
        <div className="fixed inset-0 bg-black/50 flex items-center justify-center z-50 p-4">
          <div className="bg-trading-gray rounded-xl p-6 w-full max-w-sm">
            <h3 className="text-xl font-bold mb-4">Withdraw Funds</h3>
            <input
              type="number"
              value={withdrawAmount}
              onChange={(e) => setWithdrawAmount(e.target.value)}
              placeholder="Enter amount"
              className="w-full px-4 py-3 bg-trading-darker border border-trading-light-gray rounded-lg text-white mb-4"
            />
            <div className="flex gap-3">
              <button
                onClick={() => setShowWithdrawModal(false)}
                className="flex-1 py-3 bg-trading-darker rounded-lg font-semibold"
              >
                Cancel
              </button>
              <button
                onClick={handleWithdraw}
                className="flex-1 py-3 bg-trading-red rounded-lg font-semibold text-white"
              >
                Withdraw
              </button>
            </div>
          </div>
        </div>
      )}
    </div>
  )
}

