import { defineConfig } from 'vite';

export default defineConfig({
  clearScreen: false,
  envPrefix: ['VITE_', 'TAURI_ENV_*'],
  server: {
    host: '127.0.0.1',
    port: 5173,
    strictPort: true,
    open: false,
    headers: {
      'Cache-Control': 'no-store',
    },
  },
  build: {
    target: 'es2022',
  },
});
