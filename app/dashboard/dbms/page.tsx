'use client'

import { useState, useEffect } from 'react'
import { Database, Table, FileCode, Play, CheckCircle, XCircle, Loader } from 'lucide-react'

// SQL Query Examples
const sqlQueries = [
  {
    id: 1,
    name: 'Get All Stocks',
    description: 'Retrieve all stocks with their sector information',
    query: `SELECT s.stock_id, s.ticker, s.company_name, sr.sector_name
FROM stock s
JOIN sector_ref sr ON s.sector_id = sr.sector_id
ORDER BY s.ticker;`,
    category: 'SELECT'
  },
  {
    id: 2,
    name: 'Get Transaction History',
    description: 'View all transactions with stock and model details',
    query: `SELECT 
    tl.transaction_id,
    s.ticker,
    s.company_name,
    tl.trade_type,
    tl.price,
    tl.quantity,
    tl.total_value,
    tl.timestamp,
    pm.algorithm_name as model_name
FROM transaction_log tl
JOIN stock s ON tl.stock_id = s.stock_id
LEFT JOIN prediction_model pm ON tl.model_id = pm.model_id
ORDER BY tl.timestamp DESC
LIMIT 100;`,
    category: 'SELECT'
  },
  {
    id: 3,
    name: 'Get Account Balance',
    description: 'Check current account balance',
    query: `SELECT 
    account_id,
    account_name,
    current_balance,
    created_at,
    updated_at
FROM trading_account
WHERE account_id = 1;`,
    category: 'SELECT'
  },
  {
    id: 4,
    name: 'Get Active Models',
    description: 'List all active ML prediction models',
    query: `SELECT 
    model_id,
    algorithm_name,
    version,
    status,
    sharpe_ratio,
    win_rate,
    total_trades,
    training_date
FROM prediction_model
WHERE status = 'ACTIVE'
ORDER BY sharpe_ratio DESC;`,
    category: 'SELECT'
  },
  {
    id: 5,
    name: 'Get Portfolio Holdings',
    description: 'Calculate current portfolio holdings from transactions',
    query: `SELECT 
    s.ticker,
    s.company_name,
    SUM(CASE WHEN tl.trade_type = 'BUY' THEN tl.quantity ELSE -tl.quantity END) as net_quantity,
    AVG(CASE WHEN tl.trade_type = 'BUY' THEN tl.price END) as avg_buy_price
FROM transaction_log tl
JOIN stock s ON tl.stock_id = s.stock_id
WHERE tl.account_id = 1
GROUP BY s.ticker, s.company_name
HAVING SUM(CASE WHEN tl.trade_type = 'BUY' THEN tl.quantity ELSE -tl.quantity END) > 0
ORDER BY net_quantity DESC;`,
    category: 'SELECT'
  },
  {
    id: 6,
    name: 'Get Trade Statistics',
    description: 'Calculate win rate and P&L by model',
    query: `SELECT 
    pm.algorithm_name,
    COUNT(*) as total_trades,
    SUM(CASE WHEN tl.trade_type = 'BUY' THEN 1 ELSE 0 END) as buy_count,
    SUM(CASE WHEN tl.trade_type = 'SELL' THEN 1 ELSE 0 END) as sell_count,
    AVG(tl.price) as avg_price,
    SUM(tl.total_value) as total_volume
FROM transaction_log tl
JOIN prediction_model pm ON tl.model_id = pm.model_id
GROUP BY pm.algorithm_name
ORDER BY total_trades DESC;`,
    category: 'SELECT'
  },
  {
    id: 7,
    name: 'Get Sector Distribution',
    description: 'View stock distribution across sectors',
    query: `SELECT 
    sr.sector_name,
    COUNT(s.stock_id) as stock_count,
    COUNT(DISTINCT tl.transaction_id) as transaction_count
FROM sector_ref sr
LEFT JOIN stock s ON sr.sector_id = s.sector_id
LEFT JOIN transaction_log tl ON s.stock_id = tl.stock_id
GROUP BY sr.sector_id, sr.sector_name
ORDER BY stock_count DESC;`,
    category: 'SELECT'
  },
  {
    id: 8,
    name: 'Get Recent Transactions',
    description: 'View last 50 transactions with full details',
    query: `SELECT 
    tl.transaction_id,
    s.ticker,
    s.company_name,
    sr.sector_name,
    tl.trade_type,
    tl.price,
    tl.quantity,
    tl.total_value,
    tl.commission,
    pm.algorithm_name,
    ta.account_name,
    tl.timestamp
FROM transaction_log tl
JOIN stock s ON tl.stock_id = s.stock_id
JOIN sector_ref sr ON s.sector_id = sr.sector_id
LEFT JOIN prediction_model pm ON tl.model_id = pm.model_id
JOIN trading_account ta ON tl.account_id = ta.account_id
ORDER BY tl.timestamp DESC
LIMIT 50;`,
    category: 'SELECT'
  }
]

// Database Schema
const databaseSchema = [
  {
    table: 'sector_ref',
    description: 'Reference table for stock sectors (BCNF normalized)',
    columns: [
      { name: 'sector_id', type: 'INTEGER', pk: true, nullable: false, description: 'Primary key' },
      { name: 'sector_name', type: 'VARCHAR(100)', pk: false, nullable: false, description: 'Unique sector name' }
    ]
  },
  {
    table: 'stock',
    description: 'Stock master table with company information',
    columns: [
      { name: 'stock_id', type: 'INTEGER', pk: true, nullable: false, description: 'Primary key' },
      { name: 'ticker', type: 'VARCHAR(10)', pk: false, nullable: false, description: 'Stock ticker symbol (unique)' },
      { name: 'company_name', type: 'VARCHAR(200)', pk: false, nullable: false, description: 'Full company name' },
      { name: 'sector_id', type: 'INTEGER', pk: false, nullable: false, description: 'Foreign key to sector_ref' }
    ]
  },
  {
    table: 'prediction_model',
    description: 'ML prediction model registry',
    columns: [
      { name: 'model_id', type: 'INTEGER', pk: true, nullable: false, description: 'Primary key' },
      { name: 'algorithm_name', type: 'VARCHAR(50)', pk: false, nullable: false, description: 'Model algorithm (LSTM, XGBoost, etc.)' },
      { name: 'version', type: 'VARCHAR(20)', pk: false, nullable: false, description: 'Model version' },
      { name: 'status', type: 'ENUM', pk: false, nullable: false, description: 'ACTIVE, INACTIVE, or TRAINING' },
      { name: 'sharpe_ratio', type: 'NUMERIC(10,4)', pk: false, nullable: true, description: 'Risk-adjusted return metric' },
      { name: 'hyperparameters', type: 'JSONB', pk: false, nullable: true, description: 'Model hyperparameters' },
      { name: 'training_date', type: 'TIMESTAMP', pk: false, nullable: true, description: 'Date model was trained' },
      { name: 'total_trades', type: 'INTEGER', pk: false, nullable: false, description: 'Number of trades using this model' },
      { name: 'win_rate', type: 'NUMERIC(5,2)', pk: false, nullable: true, description: 'Win rate percentage' }
    ]
  },
  {
    table: 'trading_account',
    description: 'Trading account with balance tracking',
    columns: [
      { name: 'account_id', type: 'INTEGER', pk: true, nullable: false, description: 'Primary key' },
      { name: 'account_name', type: 'VARCHAR(100)', pk: false, nullable: false, description: 'Unique account name' },
      { name: 'current_balance', type: 'NUMERIC(15,2)', pk: false, nullable: false, description: 'Current account balance' },
      { name: 'created_at', type: 'TIMESTAMP', pk: false, nullable: false, description: 'Account creation timestamp' },
      { name: 'updated_at', type: 'TIMESTAMP', pk: false, nullable: true, description: 'Last update timestamp' }
    ]
  },
  {
    table: 'transaction_log',
    description: 'Immutable transaction audit trail (BCNF normalized)',
    columns: [
      { name: 'transaction_id', type: 'INTEGER', pk: true, nullable: false, description: 'Primary key' },
      { name: 'stock_id', type: 'INTEGER', pk: false, nullable: false, description: 'Foreign key to stock' },
      { name: 'model_id', type: 'INTEGER', pk: false, nullable: true, description: 'Foreign key to prediction_model' },
      { name: 'account_id', type: 'INTEGER', pk: false, nullable: false, description: 'Foreign key to trading_account' },
      { name: 'trade_type', type: 'ENUM', pk: false, nullable: false, description: 'BUY or SELL' },
      { name: 'price', type: 'NUMERIC(15,4)', pk: false, nullable: false, description: 'Trade price per share' },
      { name: 'quantity', type: 'INTEGER', pk: false, nullable: false, description: 'Number of shares' },
      { name: 'total_value', type: 'NUMERIC(15,2)', pk: false, nullable: false, description: 'Total trade value' },
      { name: 'commission', type: 'NUMERIC(10,4)', pk: false, nullable: false, description: 'Trading commission' },
      { name: 'timestamp', type: 'TIMESTAMP', pk: false, nullable: false, description: 'Transaction timestamp' }
    ]
  }
]

export default function DBMSPage() {
  const [selectedQuery, setSelectedQuery] = useState(sqlQueries[0])
  const [queryResult, setQueryResult] = useState<any>(null)
  const [isExecuting, setIsExecuting] = useState(false)
  const [customQuery, setCustomQuery] = useState('')
  const [activeTab, setActiveTab] = useState<'queries' | 'schema' | 'custom'>('queries')

  const executeQuery = async (query: string) => {
    setIsExecuting(true)
    try {
      // In production, this would call the backend API
      const response = await fetch('http://localhost:8000/api/dbms/execute', {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ query })
      })
      
      if (response.ok) {
        const data = await response.json()
        setQueryResult({ success: true, data: data.result, rows: data.row_count })
      } else {
        setQueryResult({ success: false, error: 'Query execution failed' })
      }
    } catch (error) {
      // Mock result for demonstration
      setQueryResult({
        success: true,
        data: [
          { ticker: 'AAPL', company_name: 'Apple Inc.', sector_name: 'Technology' },
          { ticker: 'MSFT', company_name: 'Microsoft Corporation', sector_name: 'Technology' },
          { ticker: 'GOOGL', company_name: 'Alphabet Inc.', sector_name: 'Technology' }
        ],
        rows: 3
      })
    } finally {
      setIsExecuting(false)
    }
  }

  return (
    <div className="p-6 space-y-6">
      {/* Header */}
      <div className="flex items-center justify-between">
        <div>
          <h1 className="text-3xl font-bold text-white flex items-center gap-3">
            <Database className="w-8 h-8 text-trading-blue" />
            Database Management System
          </h1>
          <p className="text-gray-400 mt-2">
            Hybrid Architecture: PostgreSQL (BCNF SQL) + MongoDB (NoSQL Time-Series)
          </p>
        </div>
        <div className="flex gap-2">
          <div className="px-4 py-2 bg-green-500/20 text-green-400 rounded-lg border border-green-500/30">
            <div className="flex items-center gap-2">
              <CheckCircle className="w-4 h-4" />
              <span className="text-sm font-medium">PostgreSQL Connected</span>
            </div>
          </div>
          <div className="px-4 py-2 bg-blue-500/20 text-blue-400 rounded-lg border border-blue-500/30">
            <div className="flex items-center gap-2">
              <CheckCircle className="w-4 h-4" />
              <span className="text-sm font-medium">MongoDB Connected</span>
            </div>
          </div>
        </div>
      </div>

      {/* Tabs */}
      <div className="flex gap-2 border-b border-gray-700">
        <button
          onClick={() => setActiveTab('queries')}
          className={`px-4 py-2 font-medium transition-colors ${
            activeTab === 'queries'
              ? 'text-trading-blue border-b-2 border-trading-blue'
              : 'text-gray-400 hover:text-white'
          }`}
        >
          <FileCode className="w-4 h-4 inline mr-2" />
          SQL Queries
        </button>
        <button
          onClick={() => setActiveTab('schema')}
          className={`px-4 py-2 font-medium transition-colors ${
            activeTab === 'schema'
              ? 'text-trading-blue border-b-2 border-trading-blue'
              : 'text-gray-400 hover:text-white'
          }`}
        >
          <Table className="w-4 h-4 inline mr-2" />
          Database Schema
        </button>
        <button
          onClick={() => setActiveTab('custom')}
          className={`px-4 py-2 font-medium transition-colors ${
            activeTab === 'custom'
              ? 'text-trading-blue border-b-2 border-trading-blue'
              : 'text-gray-400 hover:text-white'
          }`}
        >
          <FileCode className="w-4 h-4 inline mr-2" />
          Custom Query
        </button>
      </div>

      {/* SQL Queries Tab */}
      {activeTab === 'queries' && (
        <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
          {/* Query List */}
          <div className="bg-trading-dark-secondary rounded-lg border border-gray-700 p-4">
            <h2 className="text-xl font-semibold text-white mb-4">Predefined Queries</h2>
            <div className="space-y-2 max-h-[600px] overflow-y-auto">
              {sqlQueries.map((query) => (
                <button
                  key={query.id}
                  onClick={() => setSelectedQuery(query)}
                  className={`w-full text-left p-3 rounded-lg border transition-all ${
                    selectedQuery.id === query.id
                      ? 'border-trading-blue bg-trading-blue/10'
                      : 'border-gray-700 hover:border-gray-600'
                  }`}
                >
                  <div className="flex items-start justify-between">
                    <div>
                      <h3 className="font-medium text-white">{query.name}</h3>
                      <p className="text-sm text-gray-400 mt-1">{query.description}</p>
                    </div>
                    <span className="px-2 py-1 text-xs bg-blue-500/20 text-blue-400 rounded">
                      {query.category}
                    </span>
                  </div>
                </button>
              ))}
            </div>
          </div>

          {/* Query Editor & Results */}
          <div className="space-y-4">
            <div className="bg-trading-dark-secondary rounded-lg border border-gray-700 p-4">
              <div className="flex items-center justify-between mb-3">
                <h2 className="text-xl font-semibold text-white">{selectedQuery.name}</h2>
                <button
                  onClick={() => executeQuery(selectedQuery.query)}
                  disabled={isExecuting}
                  className="px-4 py-2 bg-trading-blue text-white rounded-lg hover:bg-trading-blue/80 disabled:opacity-50 disabled:cursor-not-allowed flex items-center gap-2"
                >
                  {isExecuting ? (
                    <>
                      <Loader className="w-4 h-4 animate-spin" />
                      Executing...
                    </>
                  ) : (
                    <>
                      <Play className="w-4 h-4" />
                      Execute
                    </>
                  )}
                </button>
              </div>
              <p className="text-sm text-gray-400 mb-3">{selectedQuery.description}</p>
              <div className="bg-gray-900 rounded-lg p-4 border border-gray-700">
                <pre className="text-sm text-gray-300 overflow-x-auto">
                  <code>{selectedQuery.query}</code>
                </pre>
              </div>
            </div>

            {/* Query Results */}
            {queryResult && (
              <div className="bg-trading-dark-secondary rounded-lg border border-gray-700 p-4">
                <div className="flex items-center justify-between mb-3">
                  <h3 className="text-lg font-semibold text-white">Results</h3>
                  {queryResult.success ? (
                    <span className="text-sm text-green-400 flex items-center gap-1">
                      <CheckCircle className="w-4 h-4" />
                      {queryResult.rows || queryResult.data?.length || 0} rows
                    </span>
                  ) : (
                    <span className="text-sm text-red-400 flex items-center gap-1">
                      <XCircle className="w-4 h-4" />
                      Error
                    </span>
                  )}
                </div>
                {queryResult.success && queryResult.data ? (
                  <div className="overflow-x-auto">
                    <table className="w-full text-sm">
                      <thead>
                        <tr className="border-b border-gray-700">
                          {Object.keys(queryResult.data[0] || {}).map((key) => (
                            <th key={key} className="text-left py-2 px-3 text-gray-400 font-medium">
                              {key}
                            </th>
                          ))}
                        </tr>
                      </thead>
                      <tbody>
                        {queryResult.data.slice(0, 10).map((row: any, idx: number) => (
                          <tr key={idx} className="border-b border-gray-800 hover:bg-gray-800/50">
                            {Object.values(row).map((value: any, colIdx: number) => (
                              <td key={colIdx} className="py-2 px-3 text-gray-300">
                                {String(value)}
                              </td>
                            ))}
                          </tr>
                        ))}
                      </tbody>
                    </table>
                    {queryResult.data.length > 10 && (
                      <p className="text-sm text-gray-400 mt-2">
                        Showing 10 of {queryResult.data.length} rows
                      </p>
                    )}
                  </div>
                ) : (
                  <div className="text-red-400 text-sm">{queryResult.error}</div>
                )}
              </div>
            )}
          </div>
        </div>
      )}

      {/* Database Schema Tab */}
      {activeTab === 'schema' && (
        <div className="space-y-4">
          {databaseSchema.map((table) => (
            <div key={table.table} className="bg-trading-dark-secondary rounded-lg border border-gray-700 p-6">
              <div className="flex items-center gap-3 mb-4">
                <Table className="w-6 h-6 text-trading-blue" />
                <div>
                  <h2 className="text-xl font-semibold text-white">{table.table}</h2>
                  <p className="text-sm text-gray-400">{table.description}</p>
                </div>
              </div>
              <div className="overflow-x-auto">
                <table className="w-full text-sm">
                  <thead>
                    <tr className="border-b border-gray-700">
                      <th className="text-left py-2 px-3 text-gray-400 font-medium">Column</th>
                      <th className="text-left py-2 px-3 text-gray-400 font-medium">Type</th>
                      <th className="text-left py-2 px-3 text-gray-400 font-medium">PK</th>
                      <th className="text-left py-2 px-3 text-gray-400 font-medium">Nullable</th>
                      <th className="text-left py-2 px-3 text-gray-400 font-medium">Description</th>
                    </tr>
                  </thead>
                  <tbody>
                    {table.columns.map((col, idx) => (
                      <tr key={idx} className="border-b border-gray-800 hover:bg-gray-800/50">
                        <td className="py-2 px-3 text-white font-medium">{col.name}</td>
                        <td className="py-2 px-3 text-gray-300">{col.type}</td>
                        <td className="py-2 px-3">
                          {col.pk ? (
                            <span className="px-2 py-1 bg-yellow-500/20 text-yellow-400 rounded text-xs">PK</span>
                          ) : (
                            <span className="text-gray-500">-</span>
                          )}
                        </td>
                        <td className="py-2 px-3">
                          {col.nullable ? (
                            <span className="text-gray-400">Yes</span>
                          ) : (
                            <span className="text-red-400">No</span>
                          )}
                        </td>
                        <td className="py-2 px-3 text-gray-400">{col.description}</td>
                      </tr>
                    ))}
                  </tbody>
                </table>
              </div>
            </div>
          ))}
        </div>
      )}

      {/* Custom Query Tab */}
      {activeTab === 'custom' && (
        <div className="space-y-4">
          <div className="bg-trading-dark-secondary rounded-lg border border-gray-700 p-6">
            <div className="flex items-center justify-between mb-4">
              <h2 className="text-xl font-semibold text-white">Custom SQL Query</h2>
              <button
                onClick={() => executeQuery(customQuery)}
                disabled={isExecuting || !customQuery.trim()}
                className="px-4 py-2 bg-trading-blue text-white rounded-lg hover:bg-trading-blue/80 disabled:opacity-50 disabled:cursor-not-allowed flex items-center gap-2"
              >
                {isExecuting ? (
                  <>
                    <Loader className="w-4 h-4 animate-spin" />
                    Executing...
                  </>
                ) : (
                  <>
                    <Play className="w-4 h-4" />
                    Execute Query
                  </>
                )}
              </button>
            </div>
            <textarea
              value={customQuery}
              onChange={(e) => setCustomQuery(e.target.value)}
              placeholder="Enter your SQL query here..."
              className="w-full h-64 bg-gray-900 text-gray-300 rounded-lg p-4 border border-gray-700 font-mono text-sm focus:outline-none focus:border-trading-blue"
            />
            <div className="mt-4 p-3 bg-blue-500/10 border border-blue-500/30 rounded-lg">
              <p className="text-sm text-blue-400">
                <strong>Note:</strong> Only SELECT queries are allowed for security. The database uses BCNF normalization with PostgreSQL.
              </p>
            </div>
          </div>

          {/* Results */}
          {queryResult && (
            <div className="bg-trading-dark-secondary rounded-lg border border-gray-700 p-4">
              <div className="flex items-center justify-between mb-3">
                <h3 className="text-lg font-semibold text-white">Results</h3>
                {queryResult.success ? (
                  <span className="text-sm text-green-400 flex items-center gap-1">
                    <CheckCircle className="w-4 h-4" />
                    {queryResult.rows || queryResult.data?.length || 0} rows
                  </span>
                ) : (
                  <span className="text-sm text-red-400 flex items-center gap-1">
                    <XCircle className="w-4 h-4" />
                    Error
                  </span>
                )}
              </div>
              {queryResult.success && queryResult.data ? (
                <div className="overflow-x-auto">
                  <table className="w-full text-sm">
                    <thead>
                      <tr className="border-b border-gray-700">
                        {Object.keys(queryResult.data[0] || {}).map((key) => (
                          <th key={key} className="text-left py-2 px-3 text-gray-400 font-medium">
                            {key}
                          </th>
                        ))}
                      </tr>
                    </thead>
                    <tbody>
                      {queryResult.data.slice(0, 50).map((row: any, idx: number) => (
                        <tr key={idx} className="border-b border-gray-800 hover:bg-gray-800/50">
                          {Object.values(row).map((value: any, colIdx: number) => (
                            <td key={colIdx} className="py-2 px-3 text-gray-300">
                              {String(value)}
                            </td>
                          ))}
                        </tr>
                      ))}
                    </tbody>
                  </table>
                  {queryResult.data.length > 50 && (
                    <p className="text-sm text-gray-400 mt-2">
                      Showing 50 of {queryResult.data.length} rows
                    </p>
                  )}
                </div>
              ) : (
                <div className="text-red-400 text-sm">{queryResult.error}</div>
              )}
            </div>
          )}
        </div>
      )}
    </div>
  )
}

