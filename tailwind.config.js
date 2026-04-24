/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    './pages/**/*.{js,ts,jsx,tsx,mdx}',
    './components/**/*.{js,ts,jsx,tsx,mdx}',
    './app/**/*.{js,ts,jsx,tsx,mdx}',
  ],
  theme: {
    extend: {
      colors: {
        'trading-dark': '#131722',
        'trading-darker': '#0d1117',
        'trading-gray': '#1c202c',
        // Raised light gray for legibility
        'trading-light-gray': '#9ca3af',
        'trading-mid-gray': '#4b5563',
        'trading-green': '#26a69a',
        'trading-red': '#ef5350',
        'trading-blue': '#2962ff',
        'trading-yellow': '#ffb800',
      },
      fontFamily: {
        sans: ['Inter', 'system-ui', 'sans-serif'],
      },
    },
  },
  plugins: [],
}


