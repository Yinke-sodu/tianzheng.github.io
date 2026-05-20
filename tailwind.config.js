/** @type {import('tailwindcss').Config} */
export default {
  content: ['./index.html', './src/**/*.{js,jsx}'],
  theme: {
    extend: {
      fontFamily: {
        sans: ['Inter', 'ui-sans-serif', 'system-ui', 'sans-serif'],
      },
      colors: {
        ink: '#17201b',
        moss: '#4b6f52',
        clay: '#b66d4b',
        mist: '#f4f7f1',
      },
      boxShadow: {
        soft: '0 18px 50px rgba(23, 32, 27, 0.10)',
      },
    },
  },
  plugins: [],
}
