import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'

export default defineConfig({
  // GitHub Pages project site: https://andrewb76.github.io/cv/
  base: '/cv/',
  plugins: [vue()],
  build: {
    chunkSizeWarningLimit: 1200,
  },
})
