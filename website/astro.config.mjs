import { defineConfig } from 'astro/config';
import sitemap from '@astrojs/sitemap';
import tailwindcss from '@tailwindcss/vite';

// BM身心普拉提官网 — Astro 静态站点配置
// https://astro.build/config
export default defineConfig({
  // 站点 URL — 用于 sitemap 和 canonical URL 生成
  site: 'https://bm-pilates.com',

  // 纯静态输出（SSG），无后端 API
  output: 'static',

  // 小样式内联，减少请求
  build: {
    inlineStylesheets: 'auto',
  },

  // 集成：站点地图自动生成
  integrations: [
    sitemap({
      filter: (page) => !page.includes('/404'),
    }),
  ],

  // Tailwind CSS 4.x 通过 Vite 插件集成
  vite: {
    plugins: [tailwindcss()],
  },
});
