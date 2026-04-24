'use client'

import React, { createContext, useContext, useState, useEffect } from 'react'
import { useRouter } from 'next/navigation'

interface User {
  id: string
  email: string
  name: string
  accountId?: string
}

interface AuthContextType {
  user: User | null
  login: (email: string, password: string) => Promise<void>
  signup: (email: string, password: string, name: string) => Promise<void>
  logout: () => void
  loading: boolean
}

const AuthContext = createContext<AuthContextType | undefined>(undefined)

export function AuthProvider({ children }: { children: React.ReactNode }) {
  const [user, setUser] = useState<User | null>(null)
  const [loading, setLoading] = useState(true)
  const router = useRouter()

  useEffect(() => {
    // Check for stored auth token
    const storedUser = localStorage.getItem('user')
    if (storedUser) {
      try {
        setUser(JSON.parse(storedUser))
      } catch (e) {
        localStorage.removeItem('user')
      }
    }
    setLoading(false)
  }, [])

  const login = async (email: string, password: string) => {
    // TODO: Replace with actual API call
    // For now, simulate API call
    await new Promise(resolve => setTimeout(resolve, 500))
    
    // Mock user data - replace with actual API response
    const mockUser: User = {
      id: '1',
      email,
      name: 'Demo User',
      accountId: 'ACC-001',
    }
    
    setUser(mockUser)
    localStorage.setItem('user', JSON.stringify(mockUser))
    router.push('/dashboard')
  }

  const signup = async (email: string, password: string, name: string) => {
    // TODO: Replace with actual API call
    await new Promise(resolve => setTimeout(resolve, 500))
    
    const mockUser: User = {
      id: '1',
      email,
      name,
      accountId: 'ACC-001',
    }
    
    setUser(mockUser)
    localStorage.setItem('user', JSON.stringify(mockUser))
    router.push('/dashboard')
  }

  const logout = () => {
    setUser(null)
    localStorage.removeItem('user')
    router.push('/login')
  }

  return (
    <AuthContext.Provider value={{ user, login, signup, logout, loading }}>
      {children}
    </AuthContext.Provider>
  )
}

export function useAuth() {
  const context = useContext(AuthContext)
  if (context === undefined) {
    throw new Error('useAuth must be used within an AuthProvider')
  }
  return context
}


