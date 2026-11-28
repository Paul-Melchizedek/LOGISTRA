/** @type {import('tailwindcss').Config} */
export default {
  content: [
    "./index.html",
    "./src/**/*.{js,ts,jsx,tsx}",
  ],
  theme: {
    extend: {
      colors: {
        logistra: {
          bg: '#050608',
          secondary: '#0B0D10',
          surface: '#101318',
          textPrimary: '#F5F3EE',
          textSecondary: '#A6A9AF',
          muted: '#6F737A',
          gold: '#D6A85F',
          goldHighlight: '#F0C982',
          success: '#6FAF8F',
          warning: '#C89A52',
          danger: '#C86B67',
          info: '#617582',
        }
      },
      fontFamily: {
        sans: ['Inter', 'system-ui', 'sans-serif'],
      },
      animation: {
        'fade-in': 'fadeIn 1s ease-out',
        'slide-up': 'slideUp 0.8s ease-out forwards',
      },
      keyframes: {
        fadeIn: {
          '0%': { opacity: '0' },
          '100%': { opacity: '1' },
        },
        slideUp: {
          '0%': { opacity: '0', transform: 'translateY(20px)' },
          '100%': { opacity: '1', transform: 'translateY(0)' },
        }
      }
    },
  },
  plugins: [],
}
