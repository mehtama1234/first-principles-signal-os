import fs from 'node:fs';
import path from 'node:path';
import { defineConfig } from 'vite';
import react from '@vitejs/plugin-react';

// Design kit source: set DESIGN_KIT_SRC, or check the kit out at apps/web/vendor/design-kit (gitignored).
const RAW_KIT_SRC = process.env.DESIGN_KIT_SRC || path.resolve(__dirname, 'vendor/design-kit/src');
const SD_UI_SRC = fs.existsSync(RAW_KIT_SRC) ? fs.realpathSync(RAW_KIT_SRC) : RAW_KIT_SRC;

export default defineConfig({
  base: './',
  plugins: [react()],
  resolve: {
    alias: [
      { find: '@house/design-kit/fonts.css', replacement: path.join(SD_UI_SRC, 'fonts.css') },
      { find: '@house/design-kit/charts', replacement: path.join(SD_UI_SRC, 'charts/index.ts') },
      { find: '@house/design-kit/editor', replacement: path.join(SD_UI_SRC, 'editor/index.ts') },
      { find: '@house/design-kit/flow', replacement: path.join(SD_UI_SRC, 'flow/index.ts') },
      { find: '@house/design-kit/agent', replacement: path.join(SD_UI_SRC, 'agent/index.ts') },
      { find: '@house/design-kit/story', replacement: path.join(SD_UI_SRC, 'story/index.ts') },
      { find: '@house/design-kit', replacement: path.join(SD_UI_SRC, 'core.ts') },
    ],
  },
  build: {
    rollupOptions: {
      output: {
        manualChunks(id) {
          if (id.includes('node_modules/react')) return 'react-vendor';
          if (id.startsWith(path.join(SD_UI_SRC, 'charts') + path.sep)) return 'sd-charts';
          if (id.startsWith(path.join(SD_UI_SRC, 'editor') + path.sep)) return 'sd-editor';
          if (id.startsWith(path.join(SD_UI_SRC, 'flow') + path.sep)) return 'sd-flow';
          if (id.startsWith(path.join(SD_UI_SRC, 'agent') + path.sep)) return 'sd-agent';
          if (id.startsWith(path.join(SD_UI_SRC, 'story') + path.sep)) return 'sd-story';
          if (id.startsWith(SD_UI_SRC + path.sep)) return 'sd-core';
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
