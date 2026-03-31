import { defineConfig } from 'vite'
import react from '@vitejs/plugin-react'
import path from 'path'

// https://vite.dev/config/
export default defineConfig({
  plugins: [react()],
  resolve: {
    alias: {
      '@': path.resolve(__dirname, './src'),
    },
  },
  server: {
    port: 8889,
    proxy: {
      '/api': {
        target: 'http://192.168.12.196:8888',
        changeOrigin: true,
      },
    },
  },
})
