'use client'

import { useState } from 'react'
import { useAuth } from '@/contexts/AuthContext'
import { User, Mail, CreditCard, Shield, Bell, Key, Save } from 'lucide-react'

export default function AccountPage() {
  const { user } = useAuth()
  const [formData, setFormData] = useState({
    name: user?.name || '',
    email: user?.email || '',
    accountId: user?.accountId || '',
  })
  const [notifications, setNotifications] = useState({
    email: true,
    trades: true,
    alerts: false,
  })
  const [saved, setSaved] = useState(false)

  const handleSave = () => {
    // TODO: Implement save functionality
    setSaved(true)
    setTimeout(() => setSaved(false), 3000)
  }

  return (
    <div className="p-4 lg:p-8 space-y-6">
      {/* Header */}
      <div>
        <h1 className="text-3xl font-bold text-white mb-2">Account Settings</h1>
        <p className="text-trading-light-gray">
          Manage your account information and preferences
        </p>
      </div>

      {/* Profile Information */}
      <div className="glass rounded-xl p-6">
        <div className="flex items-center gap-4 mb-6">
          <div className="w-16 h-16 bg-gradient-to-br from-trading-green to-trading-blue rounded-full flex items-center justify-center">
            <User className="w-8 h-8 text-white" />
          </div>
          <div>
            <h2 className="text-xl font-bold text-white">Profile Information</h2>
            <p className="text-sm text-trading-light-gray">Update your personal details</p>
          </div>
        </div>

        <div className="space-y-4">
          <div>
            <label className="block text-sm font-medium mb-2 text-trading-light-gray">
              Full Name
            </label>
            <div className="relative">
              <User className="absolute left-3 top-1/2 transform -translate-y-1/2 w-5 h-5 text-trading-light-gray" />
              <input
                type="text"
                value={formData.name}
                onChange={(e) => setFormData({ ...formData, name: e.target.value })}
                className="w-full pl-10 pr-4 py-3 bg-trading-gray border border-trading-light-gray rounded-lg focus:outline-none focus:ring-2 focus:ring-trading-green text-white"
              />
            </div>
          </div>

          <div>
            <label className="block text-sm font-medium mb-2 text-trading-light-gray">
              Email Address
            </label>
            <div className="relative">
              <Mail className="absolute left-3 top-1/2 transform -translate-y-1/2 w-5 h-5 text-trading-light-gray" />
              <input
                type="email"
                value={formData.email}
                onChange={(e) => setFormData({ ...formData, email: e.target.value })}
                className="w-full pl-10 pr-4 py-3 bg-trading-gray border border-trading-light-gray rounded-lg focus:outline-none focus:ring-2 focus:ring-trading-green text-white"
              />
            </div>
          </div>

          <div>
            <label className="block text-sm font-medium mb-2 text-trading-light-gray">
              Account ID
            </label>
            <div className="relative">
              <CreditCard className="absolute left-3 top-1/2 transform -translate-y-1/2 w-5 h-5 text-trading-light-gray" />
              <input
                type="text"
                value={formData.accountId}
                disabled
                className="w-full pl-10 pr-4 py-3 bg-trading-darker border border-trading-light-gray rounded-lg text-trading-light-gray cursor-not-allowed"
              />
            </div>
            <p className="text-xs text-trading-light-gray mt-1">
              Account ID cannot be changed
            </p>
          </div>

          <button
            onClick={handleSave}
            className="flex items-center gap-2 px-6 py-3 bg-trading-green text-white rounded-lg hover:opacity-90 transition-opacity"
          >
            <Save size={18} />
            <span>Save Changes</span>
          </button>

          {saved && (
            <div className="bg-trading-green/20 border border-trading-green rounded-lg p-3 text-sm text-trading-green">
              Changes saved successfully!
            </div>
          )}
        </div>
      </div>

      {/* Notification Settings */}
      <div className="glass rounded-xl p-6">
        <div className="flex items-center gap-4 mb-6">
          <div className="w-12 h-12 bg-trading-blue/20 rounded-lg flex items-center justify-center">
            <Bell className="w-6 h-6 text-trading-blue" />
          </div>
          <div>
            <h2 className="text-xl font-bold text-white">Notifications</h2>
            <p className="text-sm text-trading-light-gray">Manage your notification preferences</p>
          </div>
        </div>

        <div className="space-y-4">
          {Object.entries(notifications).map(([key, value]) => (
            <div
              key={key}
              className="flex items-center justify-between p-4 bg-trading-gray rounded-lg"
            >
              <div>
                <p className="font-semibold text-white capitalize">{key}</p>
                <p className="text-sm text-trading-light-gray">
                  {key === 'email' && 'Receive email notifications'}
                  {key === 'trades' && 'Get notified about trade executions'}
                  {key === 'alerts' && 'Price alerts and market updates'}
                </p>
              </div>
              <label className="relative inline-flex items-center cursor-pointer">
                <input
                  type="checkbox"
                  checked={value}
                  onChange={(e) =>
                    setNotifications({ ...notifications, [key]: e.target.checked })
                  }
                  className="sr-only peer"
                />
                <div className="w-11 h-6 bg-trading-light-gray peer-focus:outline-none peer-focus:ring-4 peer-focus:ring-trading-green/20 rounded-full peer peer-checked:after:translate-x-full peer-checked:after:border-white after:content-[''] after:absolute after:top-[2px] after:left-[2px] after:bg-white after:border-gray-300 after:border after:rounded-full after:h-5 after:w-5 after:transition-all peer-checked:bg-trading-green"></div>
              </label>
            </div>
          ))}
        </div>
      </div>

      {/* Security */}
      <div className="glass rounded-xl p-6">
        <div className="flex items-center gap-4 mb-6">
          <div className="w-12 h-12 bg-trading-yellow/20 rounded-lg flex items-center justify-center">
            <Shield className="w-6 h-6 text-trading-yellow" />
          </div>
          <div>
            <h2 className="text-xl font-bold text-white">Security</h2>
            <p className="text-sm text-trading-light-gray">Manage your account security</p>
          </div>
        </div>

        <div className="space-y-4">
          <button className="w-full flex items-center justify-between p-4 bg-trading-gray rounded-lg hover:bg-trading-light-gray transition-colors">
            <div className="flex items-center gap-3">
              <Key className="w-5 h-5 text-trading-light-gray" />
              <div className="text-left">
                <p className="font-semibold text-white">Change Password</p>
                <p className="text-sm text-trading-light-gray">
                  Update your account password
                </p>
              </div>
            </div>
            <span className="text-trading-green">→</span>
          </button>

          <button className="w-full flex items-center justify-between p-4 bg-trading-gray rounded-lg hover:bg-trading-light-gray transition-colors">
            <div className="flex items-center gap-3">
              <Shield className="w-5 h-5 text-trading-light-gray" />
              <div className="text-left">
                <p className="font-semibold text-white">Two-Factor Authentication</p>
                <p className="text-sm text-trading-light-gray">
                  Add an extra layer of security
                </p>
              </div>
            </div>
            <span className="text-trading-green">→</span>
          </button>
        </div>
      </div>

      {/* Account Stats */}
      <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
        <div className="glass rounded-xl p-6">
          <p className="text-sm text-trading-light-gray mb-2">Member Since</p>
          <p className="text-xl font-bold text-white">Jan 2024</p>
        </div>
        <div className="glass rounded-xl p-6">
          <p className="text-sm text-trading-light-gray mb-2">Total Trades</p>
          <p className="text-xl font-bold text-white">247</p>
        </div>
        <div className="glass rounded-xl p-6">
          <p className="text-sm text-trading-light-gray mb-2">Account Status</p>
          <p className="text-xl font-bold text-trading-green">Active</p>
        </div>
      </div>
    </div>
  )
}


