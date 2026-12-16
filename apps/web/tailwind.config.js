/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        petverse: {
          bg: '#100e16',
          bgGradient: '#30234a',
          card: '#1a1624',
          border: '#ffffff18',
          primary: '#a88aff',
          primaryDark: '#6847a8',
          accent: '#b89aff',
          muted: '#a9a0b9',
          text: '#f5f1ff',
          textMuted: '#e0d8ee',
        },
      },
      fontFamily: {
        sans: ['Inter', 'ui-sans-serif', 'system-ui', 'sans-serif'],
      },
      animation: {
        'pulse-slow': 'pulse 3s cubic-bezier(0.4, 0, 0.6, 1) infinite',
        'bounce-slow': 'bounce 2s infinite',
      },
    },
  },
  plugins: [],
}