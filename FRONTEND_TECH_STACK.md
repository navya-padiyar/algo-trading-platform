# 🛠️ Frontend Technology Stack

Complete list of tools, frameworks, and libraries used in the Algo Trading Platform frontend.

---

## 🎯 Core Framework & Runtime

### **Next.js 14.0.4**
- **What it is**: React-based full-stack framework
- **Why we use it**: 
  - Server-side rendering (SSR) for better performance
  - Built-in API routes (`/app/api/`)
  - File-based routing (`/app/dashboard/`)
  - Automatic code splitting
  - Optimized production builds

### **React 18.2.0**
- **What it is**: JavaScript library for building user interfaces
- **Why we use it**:
  - Component-based architecture
  - Hooks (`useState`, `useEffect`, `useSearchParams`)
  - Client-side interactivity
  - Virtual DOM for efficient updates

### **TypeScript 5.3.3**
- **What it is**: Typed superset of JavaScript
- **Why we use it**:
  - Type safety (catches errors before runtime)
  - Better IDE autocomplete
  - Self-documenting code
  - Easier refactoring

---

## 🎨 Styling & UI

### **Tailwind CSS 3.4.0**
- **What it is**: Utility-first CSS framework
- **Why we use it**:
  - Rapid UI development
  - Consistent design system
  - Custom color palette (trading-green, trading-red, etc.)
  - Responsive design utilities
  - Dark theme support

**Custom Colors Defined:**
```javascript
'trading-dark': '#131722'      // Main background
'trading-gray': '#1c202c'       // Card backgrounds
'trading-green': '#26a69a'      // Profits/positive
'trading-red': '#ef5350'        // Losses/negative
'trading-blue': '#2962ff'       // Primary actions
'trading-yellow': '#ffb800'      // Warnings/alerts
```

### **PostCSS 8.4.32** + **Autoprefixer 10.4.16**
- **What it is**: CSS processing tools
- **Why we use it**:
  - Automatic vendor prefixes
  - CSS optimization
  - Tailwind CSS compilation

### **Inter Font** (Google Fonts)
- **What it is**: Professional sans-serif font
- **Why we use it**:
  - Clean, modern appearance
  - Excellent readability
  - Professional trading platform aesthetic

---

## 📊 Data Visualization

### **Recharts 2.10.3**
- **What it is**: React charting library built on D3.js
- **Why we use it**:
  - **LineChart**: Portfolio vs QQQ, equity curves
  - **BarChart**: Performance metrics
  - **PieChart**: Win/loss distribution
  - Responsive and customizable
  - Dark theme compatible

**Used in:**
- Analytics page (Portfolio vs QQQ graph)
- Analytics page (Unsupervised vs SPY graph)
- Trading page (price charts)
- Performance dashboards

### **Chart.js 4.4.1** + **react-chartjs-2 5.2.0**
- **What it is**: Alternative charting library
- **Why we use it**:
  - Additional chart types if needed
  - Fallback option
  - More customization options

---

## 🔧 Utilities & Helpers

### **Lucide React 0.303.0**
- **What it is**: Icon library
- **Why we use it**:
  - Beautiful, consistent icons
  - Tree-shakeable (only imports what you use)
  - Examples: `TrendingUp`, `TrendingDown`, `Play`, `Pause`, `Calendar`, `Settings`

**Icons Used:**
- `TrendingUp` / `TrendingDown` - Price movements
- `Play` / `Pause` - Model controls
- `Calendar` - Date displays
- `Settings` - Configuration
- `Target`, `Activity` - Metrics

### **clsx 2.0.0**
- **What it is**: Utility for constructing className strings
- **Why we use it**:
  - Conditional styling
  - Cleaner code than string concatenation
  - Example: `clsx('base-class', condition && 'conditional-class')`

### **date-fns 3.0.6**
- **What it is**: Date utility library
- **Why we use it**:
  - Format dates for display
  - Date calculations
  - Timezone handling

### **Axios 1.6.2**
- **What it is**: HTTP client library
- **Why we use it**:
  - API requests (if needed)
  - Better than fetch() for complex requests
  - Request/response interceptors

---

## 🏗️ Architecture & Patterns

### **App Router (Next.js 14)**
- **File Structure:**
  ```
  app/
    ├── dashboard/          # Main trading interface
    │   ├── trading/        # Trading terminal
    │   ├── models/         # ML model management
    │   ├── analytics/       # Performance analytics
    │   ├── orders/         # Order management
    │   └── positions/      # Portfolio positions
    ├── api/                # API routes
    │   └── lstm/run/       # LSTM pipeline endpoint
    └── layout.tsx          # Root layout
  ```

### **Client Components** (`'use client'`)
- **What it is**: React components that run in the browser
- **Why we use it**:
  - Interactive features (buttons, forms)
  - State management (`useState`, `useEffect`)
  - Real-time updates
  - User interactions

### **Server Components** (default)
- **What it is**: Components that render on the server
- **Why we use it**:
  - Better performance
  - SEO-friendly
  - Reduced JavaScript bundle size

---

## 📡 Data Fetching

### **Fetch API** (Built-in)
- **What it is**: Browser-native HTTP client
- **Why we use it**:
  - Load JSON data from `/public/` directory
  - Examples:
    ```typescript
    fetch('/portfolio.json')
    fetch('/lstm_preds.json')
    fetch('/portfolio_vs_qqq.json')
    ```

### **Next.js API Routes**
- **What it is**: Serverless API endpoints
- **Why we use it**:
  - `/api/lstm/run` - Triggers Python pipeline
  - Server-side logic
  - Secure backend operations

---

## 🎨 Design System

### **Glass Morphism**
- **What it is**: Frosted glass effect
- **Implementation**: Custom CSS class `.glass`
- **Used for**: Cards, panels, modals

### **Dark Theme**
- **Color Palette:**
  - Background: `#131722` (trading-dark)
  - Cards: `#1c202c` (trading-gray)
  - Text: `#ffffff` (white) / `#9ca3af` (light-gray)
  - Accents: Green (profits), Red (losses), Blue (actions)

### **Responsive Design**
- **Breakpoints**: Tailwind's default (sm, md, lg, xl)
- **Mobile-first**: Optimized for all screen sizes
- **Grid Layouts**: `grid-cols-1 md:grid-cols-2 lg:grid-cols-3`

---

## 📦 Build Tools

### **Node.js** (Runtime)
- **Version**: v24.12.0 (from your system)
- **What it is**: JavaScript runtime
- **Why we use it**: Runs Next.js development server

### **npm 11.6.2** (Package Manager)
- **What it is**: Node Package Manager
- **Why we use it**: Install and manage dependencies

### **ESLint 8.56.0**
- **What it is**: Code linting tool
- **Why we use it**: Catch errors, enforce code quality

---

## 🔄 State Management

### **React Hooks**
- **`useState`**: Component-level state
- **`useEffect`**: Side effects (data fetching, subscriptions)
- **`useSearchParams`**: URL query parameters

**Example:**
```typescript
const [portfolio, setPortfolio] = useState<PortfolioRow[]>([])
useEffect(() => {
  fetch('/portfolio.json')
    .then(res => res.json())
    .then(data => setPortfolio(data))
}, [])
```

---

## 📁 Data Flow

### **Python → JSON → Frontend**
1. **Python scripts** generate CSV files
2. **`export_jsons.py`** converts CSV → JSON
3. **JSON files** placed in `/public/` directory
4. **Frontend** fetches JSON via `fetch()`
5. **React components** render data

**Files:**
- `public/portfolio.json` - XGBoost portfolio
- `public/lstm_preds.json` - LSTM predictions
- `public/portfolio_vs_qqq.json` - Performance comparison
- `public/signals.json` - Trading signals

---

## 🚀 Development Workflow

### **Development Server**
```bash
npm run dev
# Starts Next.js dev server on http://localhost:3000
```

### **Production Build**
```bash
npm run build    # Build optimized production bundle
npm start        # Run production server
```

### **Hot Reload**
- Automatic page refresh on file changes
- Fast Refresh for React components
- Instant feedback during development

---

## 📋 Complete Dependency List

### **Production Dependencies:**
```json
{
  "next": "14.0.4",              // Framework
  "react": "^18.2.0",            // UI library
  "react-dom": "^18.2.0",        // React DOM renderer
  "recharts": "^2.10.3",         // Charts
  "chart.js": "^4.4.1",          // Alternative charts
  "react-chartjs-2": "^5.2.0",   // Chart.js React wrapper
  "lucide-react": "^0.303.0",    // Icons
  "clsx": "^2.0.0",              // Class name utility
  "date-fns": "^3.0.6",          // Date utilities
  "axios": "^1.6.2"              // HTTP client
}
```

### **Development Dependencies:**
```json
{
  "typescript": "^5.3.3",        // Type checking
  "tailwindcss": "^3.4.0",       // CSS framework
  "postcss": "^8.4.32",          // CSS processor
  "autoprefixer": "^10.4.16",    // CSS vendor prefixes
  "eslint": "^8.56.0",           // Code linting
  "@types/node": "^20.10.6",     // Node.js types
  "@types/react": "^18.2.46",    // React types
  "@types/react-dom": "^18.2.18" // React DOM types
}
```

---

## 🎯 Key Features Enabled

✅ **Server-Side Rendering** (Next.js)  
✅ **Type Safety** (TypeScript)  
✅ **Responsive Design** (Tailwind CSS)  
✅ **Data Visualization** (Recharts)  
✅ **Dark Theme** (Custom color palette)  
✅ **API Routes** (Next.js API)  
✅ **Client-Side Interactivity** (React Hooks)  
✅ **Professional Icons** (Lucide React)  

---

## 📚 Learning Resources

- **Next.js**: https://nextjs.org/docs
- **React**: https://react.dev
- **TypeScript**: https://www.typescriptlang.org/docs
- **Tailwind CSS**: https://tailwindcss.com/docs
- **Recharts**: https://recharts.org

---

**Summary**: Modern React-based trading platform using Next.js 14, TypeScript, Tailwind CSS, and Recharts for professional data visualization. 🚀


