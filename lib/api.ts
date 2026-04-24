/**
 * Frontend API Service
 * Centralized API client for backend integration
 * Falls back to static JSON files if backend is unavailable
 */

const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'

// Enhanced fetch with timeout and retry
async function fetchWithTimeout(url: string, options: RequestInit = {}, timeout: number = 5000): Promise<Response> {
  const controller = new AbortController()
  const timeoutId = setTimeout(() => controller.abort(), timeout)
  
  try {
    const response = await fetch(url, {
      ...options,
      signal: controller.signal
    })
    clearTimeout(timeoutId)
    return response
  } catch (error: any) {
    clearTimeout(timeoutId)
    if (error.name === 'AbortError') {
      throw new Error('Request timeout - backend server may be slow or not responding')
    }
    throw error
  }
}

// Helper to check if backend is available
async function checkBackendAvailable(): Promise<boolean> {
  try {
    const response = await fetch(`${API_BASE_URL}/health`, { 
      method: 'GET',
      signal: AbortSignal.timeout(2000) // 2 second timeout
    })
    return response.ok
  } catch {
    return false
  }
}

// Portfolio API
export async function getPortfolio(topK: number = 20): Promise<any[]> {
  const backendAvailable = await checkBackendAvailable()
  
  if (backendAvailable) {
    try {
      const response = await fetch(`${API_BASE_URL}/api/models/portfolio?top_k=${topK}`)
      if (response.ok) {
        return await response.json()
      }
    } catch (error) {
      console.warn('Backend API failed, falling back to static JSON', error)
    }
  }
  
  // Fallback to static JSON
  try {
    const response = await fetch('/portfolio.json')
    if (response.ok) {
      return await response.json()
    }
  } catch (error) {
    console.error('Failed to load portfolio.json', error)
  }
  
  return []
}

// Equity Curve API
export async function getEquityCurve(accountId: number = 1): Promise<any[]> {
  const backendAvailable = await checkBackendAvailable()
  
  if (backendAvailable) {
    try {
      const response = await fetch(`${API_BASE_URL}/api/analytics/equity-curve?account_id=${accountId}`)
      if (response.ok) {
        return await response.json()
      }
    } catch (error) {
      console.warn('Backend API failed, falling back to static JSON', error)
    }
  }
  
  // Fallback to static JSON
  try {
    const response = await fetch('/portfolio_vs_qqq.json')
    if (response.ok) {
      return await response.json()
    }
  } catch (error) {
    console.error('Failed to load portfolio_vs_qqq.json', error)
  }
  
  return []
}

// Unsupervised Strategy API
export async function getUnsupervisedCurve(): Promise<any[]> {
  const backendAvailable = await checkBackendAvailable()
  
  if (backendAvailable) {
    try {
      const response = await fetch(`${API_BASE_URL}/api/analytics/unsupervised-curve`)
      if (response.ok) {
        return await response.json()
      }
    } catch (error) {
      console.warn('Backend API failed, falling back to static JSON', error)
    }
  }
  
  // Fallback to static JSON
  try {
    const response = await fetch('/unsupervised_vs_spy.json')
    if (response.ok) {
      return await response.json()
    }
  } catch (error) {
    console.error('Failed to load unsupervised_vs_spy.json', error)
  }
  
  return []
}

// LSTM Predictions API
export async function getLSTMPredictions(ticker?: string): Promise<any[]> {
  const backendAvailable = await checkBackendAvailable()
  
  if (backendAvailable) {
    try {
      const url = ticker 
        ? `${API_BASE_URL}/api/lstm/predictions?ticker=${ticker}`
        : `${API_BASE_URL}/api/lstm/predictions`
      const response = await fetch(url)
      if (response.ok) {
        return await response.json()
      }
    } catch (error) {
      console.warn('Backend API failed, falling back to static JSON', error)
    }
  }
  
  // Fallback to static JSON
  try {
    const response = await fetch('/lstm_preds.json')
    if (response.ok) {
      const data = await response.json()
      if (ticker) {
        return data.filter((p: any) => p.ticker === ticker)
      }
      return data
    }
  } catch (error) {
    console.error('Failed to load lstm_preds.json', error)
  }
  
  return []
}

// Models API
export async function getModels(): Promise<any[]> {
  const backendAvailable = await checkBackendAvailable()
  
  if (backendAvailable) {
    try {
      const response = await fetch(`${API_BASE_URL}/api/models/`)
      if (response.ok) {
        return await response.json()
      }
    } catch (error) {
      console.warn('Backend API failed', error)
    }
  }
  
  return []
}

// Run LSTM Pipeline
export async function runLSTMPipeline(params: {
  top_k: number
  train_end_date: string
  test_end_date: string
}): Promise<any> {
  const backendAvailable = await checkBackendAvailable()
  
  if (backendAvailable) {
    try {
      const response = await fetch(`${API_BASE_URL}/api/lstm/run`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({
          top_k: params.top_k,
          train_end_date: params.train_end_date,
          test_end_date: params.test_end_date
        })
      })
      return await response.json()
    } catch (error) {
      throw new Error(`Backend API error: ${error}`)
    }
  }
  
  // Fallback to Next.js API route
  try {
    const response = await fetch('/api/lstm/run', {
      method: 'POST',
      headers: { 'Content-Type': 'application/json' },
      body: JSON.stringify(params)
    })
    return await response.json()
  } catch (error) {
    throw new Error(`API error: ${error}`)
  }
}

// Place Order API
export async function placeOrder(params: {
  account_id: number
  ticker: string
  trade_type: 'BUY' | 'SELL'
  quantity: number
  order_method: 'MARKET' | 'LIMIT' | 'STOP'
  limit_price?: number
  stop_price?: number
  model_id?: number
}): Promise<any> {
  // Skip health check to save time - go straight to order placement
  // Now make the actual order request with longer timeout
  try {
    const response = await fetchWithTimeout(`${API_BASE_URL}/api/trades/place-order`, {
      method: 'POST',
      headers: { 
        'Content-Type': 'application/json',
        'Accept': 'application/json'
      },
      body: JSON.stringify(params)
    }, 60000) // 60 second timeout for trade execution (allows for slow database)
    
    if (!response.ok) {
      let errorMessage = 'Order placement failed'
      try {
        const error = await response.json()
        errorMessage = error.detail || error.message || error.error || errorMessage
        
        // Clean up error messages for user display
        if (errorMessage.includes('Database connection error') || errorMessage.includes('PostgreSQL')) {
          errorMessage = 'Database not connected. Please start PostgreSQL.'
        } else if (errorMessage.includes('timeout') || errorMessage.includes('timed out')) {
          errorMessage = 'Request timed out. Please try again.'
        } else if (errorMessage.length > 150) {
          // Truncate very long error messages
          errorMessage = errorMessage.substring(0, 150) + '...'
        }
      } catch {
        if (response.status === 503) {
          errorMessage = 'Service unavailable. Please check database connection.'
        } else if (response.status === 504) {
          errorMessage = 'Request timed out. Please try again.'
        } else {
          errorMessage = `Server error: ${response.status}`
        }
      }
      throw new Error(errorMessage)
    }
    
    return await response.json()
  } catch (error: any) {
    // Provide helpful error messages
    if (error.message.includes('fetch') || error.message.includes('Failed to fetch') || error.message.includes('NetworkError')) {
      throw new Error('Backend not available. Please start the server.')
    }
    if (error.message.includes('timeout') || error.name === 'AbortError') {
      throw new Error('Request timed out. Please try again.')
    }
    throw error
  }
}

// Get Positions API
export async function getPositions(accountId: number = 1): Promise<any[]> {
  const backendAvailable = await checkBackendAvailable()
  
  if (backendAvailable) {
    try {
      const response = await fetch(`${API_BASE_URL}/api/positions/?account_id=${accountId}`)
      if (response.ok) {
        return await response.json()
      }
    } catch (error) {
      console.warn('Backend API failed for positions', error)
    }
  }
  
  return []
}

// Market Prices API
export async function getMarketPrices(tickers?: string[]): Promise<any[]> {
  const backendAvailable = await checkBackendAvailable()
  
  if (backendAvailable) {
    try {
      const url = tickers 
        ? `${API_BASE_URL}/api/market/prices?tickers=${tickers.join(',')}`
        : `${API_BASE_URL}/api/market/overview?limit=10`
      const response = await fetch(url)
      if (response.ok) {
        return await response.json()
      }
    } catch (error) {
      console.warn('Backend API failed for market prices', error)
    }
  }
  
  return []
}

// Get Stock Price API
export async function getStockPrice(ticker: string): Promise<any> {
  const backendAvailable = await checkBackendAvailable()
  
  if (backendAvailable) {
    try {
      const response = await fetch(`${API_BASE_URL}/api/market/price/${ticker}`)
      if (response.ok) {
        return await response.json()
      }
    } catch (error) {
      console.warn('Backend API failed for stock price', error)
    }
  }
  
  return null
}

// Get Price History API
export async function getPriceHistory(ticker: string, minutes: number = 60): Promise<any[]> {
  const backendAvailable = await checkBackendAvailable()
  
  if (backendAvailable) {
    try {
      const response = await fetch(`${API_BASE_URL}/api/market/price-history/${ticker}?minutes=${minutes}`)
      if (response.ok) {
        return await response.json()
      }
    } catch (error) {
      console.warn('Backend API failed for price history', error)
    }
  }
  
  return []
}

// Account Balance API
export async function getAccountBalance(accountId: number = 1): Promise<any> {
  const backendAvailable = await checkBackendAvailable()
  
  if (backendAvailable) {
    try {
      const response = await fetch(`${API_BASE_URL}/api/account/balance/${accountId}`)
      if (response.ok) {
        return await response.json()
      }
    } catch (error) {
      console.warn('Backend API failed for account balance', error)
    }
  }
  
  return { current_balance: 10000.0 } // Fallback
}

// Deposit API
export async function depositFunds(accountId: number, amount: number): Promise<any> {
  const backendAvailable = await checkBackendAvailable()
  
  if (backendAvailable) {
    try {
      const response = await fetch(`${API_BASE_URL}/api/account/deposit`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ account_id: accountId, amount })
      })
      if (!response.ok) {
        const error = await response.json()
        throw new Error(error.detail || 'Deposit failed')
      }
      return await response.json()
    } catch (error) {
      throw error
    }
  }
  
  throw new Error('Backend API not available')
}

// Withdraw API
export async function withdrawFunds(accountId: number, amount: number): Promise<any> {
  const backendAvailable = await checkBackendAvailable()
  
  if (backendAvailable) {
    try {
      const response = await fetch(`${API_BASE_URL}/api/account/withdraw`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ account_id: accountId, amount })
      })
      if (!response.ok) {
        const error = await response.json()
        throw new Error(error.detail || 'Withdraw failed')
      }
      return await response.json()
    } catch (error) {
      throw error
    }
  }
  
  throw new Error('Backend API not available')
}

// Get ML Signals API
export async function getMLSignals(params?: {
  ticker?: string
  dateFrom?: string
  dateTo?: string
  includeLSTM?: boolean
  includeXGBoost?: boolean
}): Promise<any> {
  const backendAvailable = await checkBackendAvailable()
  
  if (backendAvailable) {
    try {
      const queryParams = new URLSearchParams()
      if (params?.ticker) queryParams.append('ticker', params.ticker)
      if (params?.dateFrom) queryParams.append('date_from', params.dateFrom)
      if (params?.dateTo) queryParams.append('date_to', params.dateTo)
      if (params?.includeLSTM !== undefined) queryParams.append('include_lstm', params.includeLSTM.toString())
      if (params?.includeXGBoost !== undefined) queryParams.append('include_xgboost', params.includeXGBoost.toString())
      
      const url = `${API_BASE_URL}/api/signals/?${queryParams.toString()}`
      const response = await fetch(url)
      
      if (response.ok) {
        return await response.json()
      }
    } catch (error) {
      console.warn('Backend API failed for ML signals', error)
    }
  }
  
  // Fallback to empty signals
  return { success: false, count: 0, signals: [] }
}

// Get XGBoost Signals Only
export async function getXGBoostSignals(params?: {
  ticker?: string
  dateFrom?: string
  dateTo?: string
}): Promise<any> {
  const backendAvailable = await checkBackendAvailable()
  
  if (backendAvailable) {
    try {
      const queryParams = new URLSearchParams()
      if (params?.ticker) queryParams.append('ticker', params.ticker)
      if (params?.dateFrom) queryParams.append('date_from', params.dateFrom)
      if (params?.dateTo) queryParams.append('date_to', params.dateTo)
      
      const url = `${API_BASE_URL}/api/signals/xgboost?${queryParams.toString()}`
      const response = await fetch(url)
      
      if (response.ok) {
        return await response.json()
      }
    } catch (error) {
      console.warn('Backend API failed for XGBoost signals', error)
    }
  }
  
  return { success: false, count: 0, signals: [] }
}

// Get LSTM Signals Only
export async function getLSTMSignals(params?: {
  ticker?: string
  dateFrom?: string
  dateTo?: string
}): Promise<any> {
  const backendAvailable = await checkBackendAvailable()
  
  if (backendAvailable) {
    try {
      const queryParams = new URLSearchParams()
      if (params?.ticker) queryParams.append('ticker', params.ticker)
      if (params?.dateFrom) queryParams.append('date_from', params.dateFrom)
      if (params?.dateTo) queryParams.append('date_to', params.dateTo)
      
      const url = `${API_BASE_URL}/api/signals/lstm?${queryParams.toString()}`
      const response = await fetch(url)
      
      if (response.ok) {
        return await response.json()
      }
    } catch (error) {
      console.warn('Backend API failed for LSTM signals', error)
    }
  }
  
  return { success: false, count: 0, signals: [] }
}

// Get Latest Signals (most recent per ticker)
export async function getLatestSignals(ticker?: string): Promise<any> {
  const backendAvailable = await checkBackendAvailable()
  
  if (backendAvailable) {
    try {
      const queryParams = new URLSearchParams()
      if (ticker) queryParams.append('ticker', ticker)
      
      const url = `${API_BASE_URL}/api/signals/latest?${queryParams.toString()}`
      const response = await fetch(url)
      
      if (response.ok) {
        return await response.json()
      }
    } catch (error) {
      console.warn('Backend API failed for latest signals', error)
    }
  }
  
  return { success: false, count: 0, signals: [] }
}

// Get Recent Transactions API
export async function getRecentTransactions(accountId: number = 1, limit: number = 10): Promise<any[]> {
  const backendAvailable = await checkBackendAvailable()
  
  if (backendAvailable) {
    try {
      const response = await fetch(`${API_BASE_URL}/api/trades/history?account_id=${accountId}&limit=${limit}`)
      if (response.ok) {
        return await response.json()
      }
    } catch (error) {
      console.warn('Backend API failed for transactions', error)
    }
  }
  
  return []
}






