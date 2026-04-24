'use client'

import { useEffect, useState } from 'react'
import { Play, Pause, Settings, TrendingUp, Calendar, Loader2 } from 'lucide-react'

// Mock models data (kept for presentation styling)
const mockModels = [
  {
    id: 1,
    name: 'LSTM-v2.1',
    algorithm: 'LSTM',
    version: '2.1',
    status: 'ACTIVE',
    sharpeRatio: 1.85,
    trainingDate: '2024-01-10',
    totalTrades: 120,
    winRate: 65,
    hyperparameters: {
      epochs: 100,
      batchSize: 32,
      learningRate: 0.001,
      layers: 3,
    },
  },
  {
    id: 2,
    name: 'XGBoost-v1.5',
    algorithm: 'XGBoost',
    version: '1.5',
    status: 'ACTIVE',
    sharpeRatio: 1.42,
    trainingDate: '2024-01-05',
    totalTrades: 95,
    winRate: 58,
    hyperparameters: {
      maxDepth: 6,
      learningRate: 0.1,
      nEstimators: 100,
    },
  },
  {
    id: 3,
    name: 'LSTM-v2.0',
    algorithm: 'LSTM',
    version: '2.0',
    status: 'INACTIVE',
    sharpeRatio: 0.98,
    trainingDate: '2023-12-20',
    totalTrades: 32,
    winRate: 52,
    hyperparameters: {
      epochs: 80,
      batchSize: 32,
      learningRate: 0.001,
      layers: 2,
    },
  },
]

type PortfolioRow = {
  ticker: string
  ml_prob?: number
  close?: number
}

export default function ModelsPage() {
  const [expandedModel, setExpandedModel] = useState<number | null>(null)
  const [portfolio, setPortfolio] = useState<PortfolioRow[]>([])

  // Load latest XGBoost portfolio from backend API (with fallback to static JSON)
  useEffect(() => {
    import('@/lib/api').then(({ getPortfolio }) => {
      getPortfolio(20)
        .then((data) => setPortfolio(data))
        .catch((err) => console.error('Failed to load portfolio', err))
    })
  }, [])

  const handleToggleStatus = (modelId: number) => {
    // TODO: Implement model activation/deactivation
    alert(`Model ${modelId} status toggled`)
  }

  return (
    <div className="p-4 lg:p-8 space-y-6">
      {/* Header */}
      <div>
        <h1 className="text-3xl font-bold text-white mb-2">Prediction Models</h1>
        <p className="text-trading-light-gray">
          Manage and monitor your ML prediction models
        </p>
      </div>

      {/* Models List */}
      <div className="space-y-4">
        {mockModels.map((model) => (
          <div
            key={model.id}
            className="glass rounded-xl overflow-hidden"
          >
            <div className="p-6">
              <div className="flex items-start justify-between">
                <div className="flex-1">
                  <div className="flex items-center gap-3 mb-2">
                    <h3 className="text-xl font-bold text-white">{model.name}</h3>
                    <span className={`px-2 py-1 rounded text-xs font-semibold ${
                      model.status === 'ACTIVE'
                        ? 'bg-trading-green/20 text-trading-green'
                        : 'bg-trading-gray text-trading-light-gray'
                    }`}>
                      {model.status}
                    </span>
                  </div>
                  <p className="text-sm text-trading-light-gray mb-4">
                    {model.algorithm} Algorithm • Version {model.version}
                  </p>

                  {/* Metrics Grid */}
                  <div className="grid grid-cols-2 md:grid-cols-4 gap-4 mb-4">
                    <div>
                      <p className="text-xs text-trading-light-gray mb-1">Sharpe Ratio</p>
                      <p className="text-lg font-bold text-white">{model.sharpeRatio.toFixed(2)}</p>
                    </div>
                    <div>
                      <p className="text-xs text-trading-light-gray mb-1">Total Trades</p>
                      <p className="text-lg font-bold text-white">{model.totalTrades}</p>
                    </div>
                    <div>
                      <p className="text-xs text-trading-light-gray mb-1">Win Rate</p>
                      <p className="text-lg font-bold text-trading-green">{model.winRate}%</p>
                    </div>
                    <div>
                      <p className="text-xs text-trading-light-gray mb-1">Training Date</p>
                      <div className="flex items-center gap-1">
                        <Calendar className="w-3 h-3 text-trading-light-gray" />
                        <p className="text-sm text-white">{model.trainingDate}</p>
                      </div>
                    </div>
                  </div>

                  {/* Hyperparameters (Expanded) */}
                  {expandedModel === model.id && (
                    <div className="mt-4 p-4 bg-trading-gray rounded-lg">
                      <h4 className="text-sm font-semibold text-white mb-3">Hyperparameters</h4>
                      <div className="grid grid-cols-2 md:grid-cols-4 gap-3">
                        {Object.entries(model.hyperparameters).map(([key, value]) => (
                          <div key={key}>
                            <p className="text-xs text-trading-light-gray mb-1 capitalize">
                              {key.replace(/([A-Z])/g, ' $1').trim()}
                            </p>
                            <p className="text-sm font-semibold text-white">{value}</p>
                          </div>
                        ))}
                      </div>
                    </div>
                  )}
                </div>

                {/* Actions */}
                <div className="flex flex-col gap-2 ml-4">
                  <button
                    onClick={() => handleToggleStatus(model.id)}
                    className={`p-2 rounded-lg transition-colors ${
                      model.status === 'ACTIVE'
                        ? 'bg-trading-red/20 text-trading-red hover:bg-trading-red/30'
                        : 'bg-trading-green/20 text-trading-green hover:bg-trading-green/30'
                    }`}
                    title={model.status === 'ACTIVE' ? 'Deactivate' : 'Activate'}
                  >
                    {model.status === 'ACTIVE' ? (
                      <Pause className="w-5 h-5" />
                    ) : (
                      <Play className="w-5 h-5" />
                    )}
                  </button>
                  <button
                    onClick={() => setExpandedModel(expandedModel === model.id ? null : model.id)}
                    className="p-2 bg-trading-gray rounded-lg text-trading-light-gray hover:bg-trading-light-gray transition-colors"
                    title="View Details"
                  >
                    <Settings className="w-5 h-5" />
                  </button>
                </div>
              </div>
            </div>
          </div>
        ))}
      </div>

      {/* Summary Stats */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
        <div className="glass rounded-xl p-6">
          <p className="text-sm text-trading-light-gray mb-2">Total Models</p>
          <p className="text-2xl font-bold text-white">{mockModels.length}</p>
        </div>
        <div className="glass rounded-xl p-6">
          <p className="text-sm text-trading-light-gray mb-2">Active Models</p>
          <p className="text-2xl font-bold text-trading-green">
            {mockModels.filter(m => m.status === 'ACTIVE').length}
          </p>
        </div>
        <div className="glass rounded-xl p-6">
          <p className="text-sm text-trading-light-gray mb-2">Avg Sharpe Ratio</p>
          <p className="text-2xl font-bold text-white">
            {(mockModels.reduce((sum, m) => sum + m.sharpeRatio, 0) / mockModels.length).toFixed(2)}
          </p>
        </div>
      </div>

      {/* LSTM Prediction Controls */}
      <div className="glass rounded-xl p-6 mt-6">
        <h2 className="text-xl font-bold text-white mb-4">LSTM Price Prediction</h2>
        <p className="text-sm text-trading-light-gray mb-4">
          Configure and run LSTM predictions for XGBoost portfolio stocks
        </p>
        
        <LSTMControls />
      </div>

      {/* XGBoost Portfolio Snapshot from Python */}
      <div className="glass rounded-xl p-6 mt-6">
        <div className="flex items-center justify-between mb-4">
          <h2 className="text-xl font-bold text-white">XGBoost Portfolio (Latest Signals)</h2>
          <p className="text-xs text-trading-light-gray">
            Data loaded from Python `signals_for_tradingview.csv` via `export_jsons.py`
          </p>
        </div>
        <div className="overflow-x-auto">
          <table className="w-full text-sm">
            <thead className="bg-trading-gray border-b border-trading-light-gray">
              <tr>
                <th className="px-4 py-2 text-left text-trading-light-gray">Ticker</th>
                <th className="px-4 py-2 text-left text-trading-light-gray">ML Prob</th>
                <th className="px-4 py-2 text-left text-trading-light-gray">Last Close</th>
              </tr>
            </thead>
            <tbody>
              {portfolio.map((row) => (
                <tr key={row.ticker} className="border-b border-trading-light-gray hover:bg-trading-gray">
                  <td className="px-4 py-2 text-white font-semibold">{row.ticker}</td>
                  <td className="px-4 py-2 text-white">
                    {row.ml_prob !== undefined ? row.ml_prob.toFixed(3) : '-'}
                  </td>
                  <td className="px-4 py-2 text-white">
                    {row.close !== undefined ? row.close.toFixed(2) : '-'}
                  </td>
                </tr>
              ))}
              {portfolio.length === 0 && (
                <tr>
                  <td colSpan={3} className="px-4 py-4 text-center text-trading-light-gray">
                    No portfolio data found. Run the Python scripts (`xgboost_portfolio.py`, `compare_vs_nasdaq.py`, `export_jsons.py`)
                    and refresh this page.
                  </td>
                </tr>
              )}
            </tbody>
          </table>
        </div>
      </div>
    </div>
  )
}

// LSTM Controls Component
function LSTMControls() {
  const [topK, setTopK] = useState(20)
  const [trainEndDate, setTrainEndDate] = useState('2024-12-31')
  const [testEndDate, setTestEndDate] = useState('2025-12-31')
  const [isRunning, setIsRunning] = useState(false)
  const [status, setStatus] = useState<string | null>(null)

  const handleRunLSTM = async () => {
    setIsRunning(true)
    setStatus('Running XGBoost and LSTM pipeline... This may take a few minutes.')

    try {
      // Use the real-time predictions script that runs everything
      const response = await fetch('/api/lstm/run', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          top_k: topK,
          train_end_date: trainEndDate,
          test_end_date: testEndDate,
        }),
      })

      const data = await response.json()

      if (data.success !== false) {
        setStatus('✓ Pipeline completed! XGBoost portfolio and LSTM predictions are ready.')
        // Refresh portfolio after a delay
        setTimeout(() => window.location.reload(), 2000)
      } else {
        setStatus(`✗ Error: ${data.error || 'Unknown error'}`)
      }
    } catch (error: any) {
      setStatus(`✗ Failed: ${error.message}`)
    } finally {
      setIsRunning(false)
    }
  }

  return (
    <div className="space-y-4">
      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
        {/* Portfolio Size */}
        <div>
          <label className="block text-sm text-trading-light-gray mb-2">
            Portfolio Size (top_k)
          </label>
          <input
            type="number"
            min="5"
            max="50"
            value={topK}
            onChange={(e) => setTopK(parseInt(e.target.value) || 20)}
            className="w-full px-4 py-2 bg-trading-gray border border-trading-light-gray rounded-lg text-white focus:outline-none focus:border-trading-blue"
          />
        </div>

        {/* Training End Date */}
        <div>
          <label className="block text-sm text-trading-light-gray mb-2">
            Training End Date
          </label>
          <input
            type="date"
            value={trainEndDate}
            onChange={(e) => setTrainEndDate(e.target.value)}
            className="w-full px-4 py-2 bg-trading-gray border border-trading-light-gray rounded-lg text-white focus:outline-none focus:border-trading-blue"
          />
        </div>

        {/* Prediction End Date */}
        <div>
          <label className="block text-sm text-trading-light-gray mb-2">
            Prediction End Date
          </label>
          <input
            type="date"
            value={testEndDate}
            onChange={(e) => setTestEndDate(e.target.value)}
            className="w-full px-4 py-2 bg-trading-gray border border-trading-light-gray rounded-lg text-white focus:outline-none focus:border-trading-blue"
          />
        </div>
      </div>

      {/* Status Message */}
      {status && (
        <div className={`p-3 rounded-lg text-sm ${
          status.startsWith('✓') 
            ? 'bg-trading-green/20 text-trading-green' 
            : 'bg-trading-red/20 text-trading-red'
        }`}>
          {status}
        </div>
      )}

      {/* Run Button */}
      <button
        onClick={handleRunLSTM}
        disabled={isRunning || new Date(trainEndDate) >= new Date(testEndDate)}
        className="w-full px-6 py-3 bg-trading-blue hover:bg-trading-blue/80 disabled:bg-trading-gray disabled:text-trading-light-gray disabled:cursor-not-allowed rounded-lg text-white font-semibold transition-colors flex items-center justify-center gap-2"
      >
        {isRunning ? (
          <>
            <Loader2 className="w-5 h-5 animate-spin" />
            Running Pipeline...
          </>
        ) : (
          <>
            <Play className="w-5 h-5" />
            Run LSTM Pipeline
          </>
        )}
      </button>

      <p className="text-xs text-trading-light-gray">
        This runs both XGBoost portfolio selection and LSTM predictions automatically. No manual steps required.
      </p>
    </div>
  )
}

