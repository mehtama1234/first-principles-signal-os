import path from 'node:path';
import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';

const SD_UI_SRC = process.env.SIGNAL_DESK_UI_SRC || '/home/antigravity/mehtama1234/signal-desk-ui/src';

export default defineConfig({
  base: './',
  plugins: [react()],
  resolve: {
    alias: [
      { find: '@mehtama1234/signal-desk-ui/fonts.css', replacement: path.join(SD_UI_SRC, 'fonts.css') },
      { find: '@mehtama1234/signal-desk-ui/charts', replacement: path.join(SD_UI_SRC, 'charts/index.ts') },
      { find: '@mehtama1234/signal-desk-ui/editor', replacement: path.join(SD_UI_SRC, 'editor/index.ts') },
      { find: '@mehtama1234/signal-desk-ui/flow', replacement: path.join(SD_UI_SRC, 'flow/index.ts') },
      { find: '@mehtama1234/signal-desk-ui/agent', replacement: path.join(SD_UI_SRC, 'agent/index.ts') },
      { find: '@mehtama1234/signal-desk-ui/story', replacement: path.join(SD_UI_SRC, 'story/index.ts') },
      { find: '@mehtama1234/signal-desk-ui', replacement: path.join(SD_UI_SRC, 'core.ts') },
    ],
  },
  build: {
    rollupOptions: {
      output: {
        manualChunks(id) {
          if (id.includes('node_modules/react')) return 'react-vendor';
          if (id.includes('/signal-desk-ui/src/charts/')) return 'sd-charts';
          if (id.includes('/signal-desk-ui/src/editor/')) return 'sd-editor';
          if (id.includes('/signal-desk-ui/src/flow/')) return 'sd-flow';
          if (id.includes('/signal-desk-ui/src/agent/')) return 'sd-agent';
          if (id.includes('/signal-desk-ui/src/story/')) return 'sd-story';
          if (id.includes('/signal-desk-ui/src/')) return 'sd-core';
          return undefined;
        },
      },
    },
  },
  server: {
    fs: {
      allow: [path.resolve(__dirname), path.resolve(SD_UI_SRC, '..')],
    },
    proxy: {
      '/api': {
        target: process.env.VITE_API_ORIGIN || 'http://127.0.0.1:8000',
        changeOrigin: true,
      },
    },
  },
});
