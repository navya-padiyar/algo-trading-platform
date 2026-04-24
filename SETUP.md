# Setup & Run Commands

## Quick Start

### 1. Install Dependencies

```bash
npm install
```

Or if you prefer yarn:
```bash
yarn install
```

Or pnpm:
```bash
pnpm install
```

### 2. Run Development Server

```bash
npm run dev
```

The application will start at: **http://localhost:3000**

### 3. Open in Browser

Once the server is running, open your browser and navigate to:
```
http://localhost:3000
```

You'll be redirected to the login page. Use any email/password to login (demo mode).

---

## Available Commands

### Development
```bash
# Start development server
npm run dev

# Start with specific port
PORT=3001 npm run dev
```

### Production Build
```bash
# Build for production
npm run build

# Start production server
npm start
```

### Linting
```bash
# Check for linting errors
npm run lint

# Fix linting errors automatically
npm run lint -- --fix
```

### Type Checking
```bash
# Check TypeScript types (if you have tsc installed globally)
npx tsc --noEmit
```

---

## Troubleshooting

### Port Already in Use
If port 3000 is already in use:
```bash
# Windows PowerShell
$env:PORT=3001; npm run dev

# Windows CMD
set PORT=3001 && npm run dev

# Linux/Mac
PORT=3001 npm run dev
```

### Clear Cache and Reinstall
```bash
# Remove node_modules and lock file
rm -rf node_modules package-lock.json

# Reinstall
npm install

# Run again
npm run dev
```

### Fix Dependency Issues
```bash
# Clear npm cache
npm cache clean --force

# Reinstall
npm install
```

---

## First Time Setup (Complete Guide)

### Step 1: Navigate to Project Directory
```bash
cd AlgoTrading_Project
```

### Step 2: Install Dependencies
```bash
npm install
```

This will install:
- Next.js 14
- React 18
- TypeScript
- Tailwind CSS
- Recharts (for charts)
- Lucide React (icons)
- Other dependencies

### Step 3: Start Development Server
```bash
npm run dev
```

### Step 4: Access the Application
Open your browser and go to:
```
http://localhost:3000
```

### Step 5: Login
- Click "Sign Up" or use "Login"
- Enter any email and password (demo mode)
- You'll be redirected to the dashboard

---

## Development Workflow

### Hot Reload
The development server supports hot reload. Any changes you make to files will automatically refresh in the browser.

### File Structure
```
AlgoTrading_Project/
├── app/                    # Next.js app directory
├── components/            # React components
├── contexts/             # React contexts (Auth)
├── public/               # Static files
├── package.json          # Dependencies
└── tailwind.config.js    # Tailwind configuration
```

### Making Changes
1. Edit files in `app/` or `components/`
2. Save the file
3. Browser automatically refreshes
4. See your changes instantly

---

## Production Deployment

### Build for Production
```bash
npm run build
```

### Test Production Build Locally
```bash
npm run build
npm start
```

### Deploy to Vercel (Recommended)
```bash
# Install Vercel CLI
npm i -g vercel

# Deploy
vercel
```

### Deploy to Other Platforms
The app can be deployed to:
- **Vercel** (recommended for Next.js)
- **Netlify**
- **AWS Amplify**
- **Railway**
- **Render**
- Any Node.js hosting platform

---

## Environment Variables (Optional)

Create a `.env.local` file for API endpoints:

```bash
# .env.local
NEXT_PUBLIC_API_URL=http://localhost:8000
NEXT_PUBLIC_WS_URL=ws://localhost:8000
```

Then access in code:
```typescript
const apiUrl = process.env.NEXT_PUBLIC_API_URL
```

---

## Common Issues & Solutions

### Issue: Module not found
**Solution:**
```bash
rm -rf node_modules package-lock.json
npm install
```

### Issue: Port 3000 already in use
**Solution:**
```bash
# Kill process on port 3000 (Windows)
netstat -ano | findstr :3000
taskkill /PID <PID> /F

# Kill process on port 3000 (Mac/Linux)
lsof -ti:3000 | xargs kill -9

# Or use different port
PORT=3001 npm run dev
```

### Issue: TypeScript errors
**Solution:**
```bash
# Check if types are installed
npm install --save-dev @types/node @types/react @types/react-dom

# Clear Next.js cache
rm -rf .next
npm run dev
```

### Issue: Tailwind styles not working
**Solution:**
```bash
# Ensure Tailwind is configured
# Check tailwind.config.js exists
# Check postcss.config.js exists
# Restart dev server
```

---

## Next Steps After Running

1. **Explore the Dashboard**: Navigate through all pages
2. **Test Features**: Try adding stocks to watchlist, placing orders
3. **Connect Backend**: Update API endpoints in context files
4. **Customize**: Modify colors, add features, integrate your ML models

---

## Quick Reference

| Command | Description |
|---------|-------------|
| `npm install` | Install dependencies |
| `npm run dev` | Start development server |
| `npm run build` | Build for production |
| `npm start` | Start production server |
| `npm run lint` | Check code quality |

---

## Need Help?

- Check `README.md` for feature documentation
- Check `FEATURES.md` for complete feature list
- Review code comments for integration points
- All API integration points are marked with `TODO` comments

