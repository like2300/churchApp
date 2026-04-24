/** @type {import('tailwindcss').Config} */
module.exports = {
  content: [
    './templates/**/*.html',
    './**/templates/**/*.html',
    './**/*.py',
  ],
  theme: {
    extend: {
      colors: {
        primary: '#3b82f6',
        dark: '#0f172a',
        sidebar: '#050a18',
      }
    },
  },
  plugins: [],
}
