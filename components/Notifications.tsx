'use client'

import { Bell, X, CheckCircle, AlertCircle, Info } from 'lucide-react'
import { useState } from 'react'

interface Notification {
  id: number
  type: 'SUCCESS' | 'WARNING' | 'INFO'
  title: string
  message: string
  timestamp: string
  read: boolean
}

export default function Notifications() {
  const [notifications, setNotifications] = useState<Notification[]>([
    {
      id: 1,
      type: 'SUCCESS',
      title: 'Order Executed',
      message: 'BUY order for AAPL (10 shares) executed at $178.25',
      timestamp: '2 minutes ago',
      read: false,
    },
    {
      id: 2,
      type: 'INFO',
      title: 'Model Signal',
      message: 'LSTM-v2.1 generated BUY signal for MSFT',
      timestamp: '15 minutes ago',
      read: false,
    },
    {
      id: 3,
      type: 'WARNING',
      title: 'Price Alert',
      message: 'TSLA dropped below $250',
      timestamp: '1 hour ago',
      read: true,
    },
  ])

  const [isOpen, setIsOpen] = useState(false)
  const unreadCount = notifications.filter(n => !n.read).length

  const getIcon = (type: string) => {
    switch (type) {
      case 'SUCCESS':
        return <CheckCircle className="w-5 h-5 text-trading-green" />
      case 'WARNING':
        return <AlertCircle className="w-5 h-5 text-trading-yellow" />
      case 'INFO':
        return <Info className="w-5 h-5 text-trading-blue" />
      default:
        return null
    }
  }

  const markAsRead = (id: number) => {
    setNotifications(notifications.map(n => n.id === id ? { ...n, read: true } : n))
  }

  const removeNotification = (id: number) => {
    setNotifications(notifications.filter(n => n.id !== id))
  }

  return (
    <div className="relative">
      <button
        onClick={() => setIsOpen(!isOpen)}
        className="relative p-2 hover:bg-trading-light-gray rounded-lg transition-colors"
      >
        <Bell className="w-5 h-5 text-trading-light-gray" />
        {unreadCount > 0 && (
          <span className="absolute top-1 right-1 w-2 h-2 bg-trading-red rounded-full"></span>
        )}
      </button>

      {isOpen && (
        <>
          <div
            className="fixed inset-0 z-40"
            onClick={() => setIsOpen(false)}
          />
          <div className="absolute right-0 top-12 w-80 bg-trading-gray border border-trading-light-gray rounded-xl shadow-2xl z-50 max-h-96 overflow-hidden flex flex-col">
            <div className="p-4 border-b border-trading-light-gray flex items-center justify-between">
              <h3 className="font-semibold text-white">Notifications</h3>
              {unreadCount > 0 && (
                <span className="px-2 py-1 bg-trading-green text-white rounded text-xs">
                  {unreadCount} new
                </span>
              )}
            </div>
            <div className="overflow-y-auto flex-1">
              {notifications.length === 0 ? (
                <div className="p-8 text-center">
                  <p className="text-trading-light-gray">No notifications</p>
                </div>
              ) : (
                <div className="divide-y divide-trading-light-gray">
                  {notifications.map((notification) => (
                    <div
                      key={notification.id}
                      className={`p-4 hover:bg-trading-light-gray transition-colors ${
                        !notification.read ? 'bg-trading-green/5' : ''
                      }`}
                    >
                      <div className="flex items-start gap-3">
                        {getIcon(notification.type)}
                        <div className="flex-1 min-w-0">
                          <p className="font-semibold text-white text-sm mb-1">
                            {notification.title}
                          </p>
                          <p className="text-xs text-trading-light-gray mb-2">
                            {notification.message}
                          </p>
                          <p className="text-xs text-trading-light-gray">
                            {notification.timestamp}
                          </p>
                        </div>
                        <div className="flex flex-col gap-1">
                          {!notification.read && (
                            <button
                              onClick={() => markAsRead(notification.id)}
                              className="p-1 hover:bg-trading-green/20 rounded"
                            >
                              <CheckCircle className="w-3 h-3 text-trading-green" />
                            </button>
                          )}
                          <button
                            onClick={() => removeNotification(notification.id)}
                            className="p-1 hover:bg-trading-red/20 rounded"
                          >
                            <X className="w-3 h-3 text-trading-red" />
                          </button>
                        </div>
                      </div>
                    </div>
                  ))}
                </div>
              )}
            </div>
          </div>
        </>
      )}
    </div>
  )
}

