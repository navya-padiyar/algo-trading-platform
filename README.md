# Algo Trading Platform - Frontend

A modern, TradingView-inspired frontend for the Algorithmic Trading Prediction System built with Next.js, TypeScript, and Tailwind CSS.

## Features

- 🔐 **Authentication System** - Login and signup with secure session management
- 📊 **Dashboard** - Comprehensive overview with portfolio performance charts and market status
- 🌐 **Markets & Watchlist** - Explore stocks, build watchlists, and filter by sector
- 💹 **Trading Terminal** - Professional 3-panel layout with interactive charts and order entry
- 📦 **Positions** - Real-time position tracking with P&L analysis
- 📋 **Orders** - Manage pending, filled, and cancelled orders (Market/Limit/Stop)
- 💼 **Trade History** - View and filter all trading transactions
- 📈 **Holdings** - Track your stock portfolio with detailed analytics and allocation charts
- 📊 **Analytics** - Strategy performance insights, win rates, Sharpe ratios, and comparisons
- 🤖 **Models** - Manage ML prediction models (LSTM, XGBoost) with activation controls
- 🔔 **Notifications** - Real-time alerts for orders, signals, and price alerts
- ⚙️ **Account Settings** - Manage profile, notifications, and security

## Design

The frontend features a TradingView-inspired dark theme with:
- Modern glassmorphism effects
- Smooth animations and transitions
- Responsive design for mobile and desktop
- Interactive charts using Recharts
- Professional color scheme (dark backgrounds with green/red for gains/losses)

## Tech Stack

- **Next.js 14** - React framework with App Router
- **TypeScript** - Type-safe development
- **Tailwind CSS** - Utility-first CSS framework
- **Recharts** - Chart library for data visualization
- **Lucide React** - Modern icon library
- **Context API** - State management for authentication

## Getting Started

### Prerequisites

- Node.js 18+ and npm/yarn/pnpm

### Installation

1. Install dependencies:
```bash
npm install
# or
yarn install
# or
pnpm install
```

2. Run the development server:
```bash
npm run dev
# or
yarn dev
# or
pnpm dev
```

3. Open [http://localhost:3000](http://localhost:3000) in your browser

### Demo Credentials

You can use any email/password combination to login. The authentication is currently mocked for demonstration purposes.

## Project Structure

```
├── app/
│   ├── dashboard/          # Dashboard pages
│   │   ├── page.tsx       # Main dashboard
│   │   ├── markets/       # Markets & watchlist
│   │   ├── trading/       # Trading terminal
│   │   ├── positions/     # Positions page
│   │   ├── orders/        # Orders management
│   │   ├── trades/        # Trade history
│   │   ├── holdings/      # Holdings page
│   │   ├── analytics/     # Analytics & insights
│   │   ├── models/        # ML models management
│   │   └── account/        # Account settings
│   ├── login/             # Login/signup page
│   ├── layout.tsx         # Root layout
│   ├── page.tsx           # Home page (redirects)
│   └── globals.css        # Global styles
├── components/
│   ├── DashboardLayout.tsx # Dashboard layout component
│   ├── Watchlist.tsx      # Watchlist component
│   └── Notifications.tsx  # Notifications component
├── contexts/
│   └── AuthContext.tsx    # Authentication context
└── public/                # Static assets
```

## Features Overview

### Dashboard
- Account overview cards (Total Value, Cash Balance, Day Change, Total Profit)
- Portfolio performance chart
- Recent trades list
- Top holdings summary
- Market status indicator

### Markets & Watchlist
- Stock search and exploration
- Sector and industry filters
- Add/remove watchlist items
- Sort by price, change, or volume
- Click to open trading terminal

### Trading Terminal
- 3-panel layout (Watchlist | Chart | Order Entry)
- Interactive price charts with timeframes
- Technical indicators toggle (RSI, MACD, SMA, ATR)
- Order entry with Market/Limit/Stop options
- Real-time price updates
- Quick quantity buttons

### Positions
- Open positions table
- P&L performance chart
- Position distribution chart
- Long/Short position tracking
- Real-time P&L calculations

### Orders
- Separate orders management page
- Filter by status (Pending, Filled, Cancelled)
- Cancel pending orders
- Order type display (Market/Limit/Stop)
- Order statistics

### Trade History
- Complete trades table with filtering
- Search by ticker
- Filter by trade type (Buy/Sell)
- Export functionality (UI ready)
- Trade statistics

### Holdings
- Detailed holdings list with company information
- Portfolio allocation pie chart
- Search functionality
- Gain/loss indicators
- Sector tags

### Analytics
- Win/Loss ratio visualization
- Sharpe ratio tracking
- Monthly P&L charts
- Strategy comparison tables
- Trade volume analysis
- Performance metrics

### Models
- List all prediction models
- Model activation/deactivation
- Performance metrics (Sharpe ratio, win rate)
- Hyperparameters display
- Training date tracking
- Model comparison

### Notifications
- Real-time notification bell
- Order execution alerts
- Model signal notifications
- Price alerts
- Mark as read functionality

### Account Settings
- Profile information management
- Notification preferences
- Security settings
- Account statistics

## API Integration

Currently, the frontend uses mock data. To integrate with your backend API:

1. Update `contexts/AuthContext.tsx` to call your authentication endpoints
2. Create API utility functions in a new `lib/api.ts` file
3. Replace mock data in dashboard pages with API calls
4. Add environment variables for API endpoints in `.env.local`

Example API integration:
```typescript
// lib/api.ts
const API_BASE_URL = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000'

export async function getTrades() {
  const response = await fetch(`${API_BASE_URL}/api/trades`)
  return response.json()
}
```

## Customization

### Colors
Edit `tailwind.config.js` to customize the color scheme:
- `trading-dark`: Main background
- `trading-green`: Positive values/gains
- `trading-red`: Negative values/losses
- `trading-blue`: Accent color

### Styling
Global styles can be modified in `app/globals.css`

## Building for Production

```bash
npm run build
npm start
```

## Contributing

This is a frontend contribution to the Algo Trading Project. The backend integration points are clearly marked with TODO comments for easy identification.

## License

Part of the Algo Trading Project - DBMS Lab EL Report


