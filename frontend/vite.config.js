import { defineConfig } from 'vite'
import vue from '@vitejs/plugin-vue'

// https://vitejs.dev/config/
export default defineConfig({
  plugins: [vue()],
  server: {
    host: true,      // Dışarıdan erişime izin ver
    port: 80,        // Docker içinde 80 portunu kullanacağız
    strictPort: true,
    watch: {
      usePolling: true // Windows'ta dosyalar değişince hemen algılaması için
    }
  }
})