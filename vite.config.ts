import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';
import { cpSync } from 'node:fs';
import { fileURLToPath, URL } from 'node:url';

// https://vitejs.dev/config/
export default defineConfig({
  base: './',
  plugins: [
    react(),
    {
      // The pages load assets/ui.js as a classic script so they also work
      // without a build step; Vite only bundles module scripts, so copy it.
      closeBundle() {
        cpSync(
          fileURLToPath(new URL('./assets/ui.js', import.meta.url)),
          fileURLToPath(new URL('./dist/assets/ui.js', import.meta.url)),
        );
      },
    },
  ],
  resolve: {
    alias: {
      '@': fileURLToPath(new URL('./src', import.meta.url)),
    },
  },
  optimizeDeps: {
    exclude: ['lucide-react'],
  },
  build: {
    rollupOptions: {
      input: {
        main: fileURLToPath(new URL('./index.html', import.meta.url)),
        kk: fileURLToPath(new URL('./kk.html', import.meta.url)),
        ru: fileURLToPath(new URL('./ru.html', import.meta.url)),
      },
    },
  },
});
