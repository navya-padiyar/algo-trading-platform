'use client'

import { useAuth } from '@/contexts/AuthContext'
import { useRouter, usePathname } from 'next/navigation'
import Link from 'next/link'
import {
  LayoutDashboard,
  TrendingUp,
  Wallet,
  BarChart3,
  Settings,
  LogOut,
  Menu,
  X,
  Database,
} from 'lucide-react'
import { useState } from 'react'
import Notifications from './Notifications'

export default function DashboardLayout({
  children,
}: {
  children: React.ReactNode
}) {
  const { user, logout } = useAuth()
  const router = useRouter()
  const pathname = usePathname()
  const [sidebarOpen, setSidebarOpen] = useState(false)

  const handleLogout = () => {
    logout()
  }

  const navItems = [
    { href: '/dashboard', icon: LayoutDashboard, label: 'Dashboard' },
    { href: '/dashboard/markets', icon: BarChart3, label: 'Markets' },
    { href: '/dashboard/trading', icon: TrendingUp, label: 'Trading' },
    { href: '/dashboard/positions', icon: Wallet, label: 'Positions' },
    { href: '/dashboard/orders', icon: BarChart3, label: 'Orders' },
    { href: '/dashboard/trades', icon: TrendingUp, label: 'Trade History' },
    { href: '/dashboard/holdings', icon: Wallet, label: 'Holdings' },
    { href: '/dashboard/analytics', icon: BarChart3, label: 'Analytics' },
    { href: '/dashboard/models', icon: Settings, label: 'Models' },
    { href: '/dashboard/dbms', icon: Database, label: 'DBMS' },
    { href: '/dashboard/account', icon: Settings, label: 'Account' },
  ]

  return (
    <div className="min-h-screen bg-trading-dark">
      {/* Mobile Header */}
      <div className="lg:hidden bg-trading-gray border-b border-trading-light-gray px-4 py-3 flex items-center justify-between">
        <h1 className="text-xl font-bold gradient-text">Algo Trading</h1>
        <div className="flex items-center gap-2">
          <Notifications />
          <button
            onClick={() => setSidebarOpen(!sidebarOpen)}
            className="text-white p-2"
          >
            {sidebarOpen ? <X size={24} /> : <Menu size={24} />}
          </button>
        </div>
      </div>

      <div className="flex">
        {/* Sidebar */}
        <aside
          className={`fixed lg:static inset-y-0 left-0 z-50 w-64 bg-trading-gray border-r border-trading-light-gray transform ${
            sidebarOpen ? 'translate-x-0' : '-translate-x-full'
          } lg:translate-x-0 transition-transform duration-300 ease-in-out`}
        >
          <div className="flex flex-col h-full">
            {/* Logo */}
            <div className="p-6 border-b border-trading-light-gray">
              <h1 className="text-2xl font-bold gradient-text">Algo Trading</h1>
              <p className="text-xs text-trading-light-gray mt-1">
                Prediction System
              </p>
              <div className="mt-3 flex items-center gap-2">
                <div className="w-2 h-2 bg-trading-green rounded-full animate-pulse"></div>
                <span className="text-xs text-trading-green font-semibold">Market Open</span>
              </div>
            </div>

            {/* Navigation */}
            <nav className="flex-1 p-4 space-y-2">
              {navItems.map((item) => {
                const Icon = item.icon
                const isActive = pathname === item.href
                return (
                  <Link
                    key={item.href}
                    href={item.href}
                    onClick={() => setSidebarOpen(false)}
                    className={`flex items-center gap-3 px-4 py-3 rounded-lg transition-all ${
                      isActive
                        ? 'bg-trading-green text-white'
                        : 'text-trading-light-gray hover:bg-trading-light-gray hover:text-white'
                    }`}
                  >
                    <Icon size={20} />
                    <span className="font-medium">{item.label}</span>
                  </Link>
                )
              })}
            </nav>

            {/* User Info & Logout */}
            <div className="p-4 border-t border-trading-light-gray">
              <div className="mb-4">
                <div className="flex items-center justify-between mb-2">
                  <div>
                    <p className="text-sm font-semibold text-white">{user?.name}</p>
                    <p className="text-xs text-trading-light-gray">{user?.email}</p>
                  </div>
                  <Notifications />
                </div>
              </div>
              <button
                onClick={handleLogout}
                className="w-full flex items-center gap-3 px-4 py-3 rounded-lg text-trading-red hover:bg-trading-red/10 transition-all"
              >
                <LogOut size={20} />
                <span className="font-medium">Logout</span>
              </button>
            </div>
          </div>
        </aside>

        {/* Main Content */}
        <main className="flex-1 lg:ml-0">
          {/* Overlay for mobile */}
          {sidebarOpen && (
            <div
              className="fixed inset-0 bg-black/50 z-40 lg:hidden"
              onClick={() => setSidebarOpen(false)}
            />
          )}
          {children}
        </main>
      </div>
    </div>
  )
}


