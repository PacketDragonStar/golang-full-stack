import { defineUserConfig } from "vuepress";
import { viteBundler } from '@vuepress/bundler-vite'
import { tocPlugin } from '@vuepress/plugin-toc'
import theme from "./theme.js";
import { googleAnalyticsPlugin } from '@vuepress/plugin-google-analytics'
import viteCompression from 'vite-plugin-compression'
import viteImagemin from 'vite-plugin-imagemin'
import { metaName, metaProperty, ogImageTags } from "./helpers.js";
import {
  SITE_URL, SITE_TITLE, SITE_DESCRIPTION,
  AUTHOR_URL, CDN_URL, LOGO_PATH, LOGO_FULL_URL, GA_ID, THEME_COLOR,
} from "./constants.js";

export default defineUserConfig({
  base: "/",

  lang: "zh-CN",
  title: SITE_TITLE,
  description: SITE_DESCRIPTION,
  bundler: viteBundler({
    viteOptions: {
      plugins: [
        viteCompression({ algorithm: 'brotliCompress' }),
        viteCompression({ algorithm: 'gzip' }),
        viteImagemin({
          gifsicle: { optimizationLevel: 3 },
          mozjpeg: { quality: 75 },
          pngquant: { quality: [0.6, 0.8] },
          svgo: {}
        })
      ]
    },
    vuePluginOptions: {},
  }),
    head: [
    ["link", { rel: "preconnect", href: "https://fonts.googleapis.com" }],
    ["link", { rel: "preconnect", href: "https://fonts.gstatic.com", crossorigin: true }],
    ["link", { rel: "stylesheet", href: "https://fonts.googleapis.com/css2?family=Inter:wght@400;500;700&display=swap" }],
    ["link", { rel: "dns-prefetch", href: CDN_URL }],
    ["link", { rel: "preconnect", href: CDN_URL, crossorigin: true }],
    ["link", { rel: "alternate", type: "application/rss+xml", title: "RSS", href: "/feed.xml" }],
    ["link", { rel: "alternate", hreflang: "zh-CN", href: `${SITE_URL}/` }],
    ["link", { rel: "preload", as: "image", href: LOGO_PATH }],
    metaName(
      "keywords",
      "Golang基础, Golang源码, 数据库原理, MySQL, ElasticSearch, 微服务架构, Kafka消息队列, Nginx服务器, Redis缓存, RocketMQ, Kubernetes, Docker容器化, k8s集群管理, CI/CD持续集成, Linux操作系统, DevOps文化, 分布式系统, 中间件技术, 开发工具集, Git版本控制, IDE集成开发环境, 源码阅读技巧, 读书笔记分享, 开源项目资源",
    ),
    metaName("description", SITE_DESCRIPTION),
    metaName("author", `https://www.${AUTHOR_URL.replace("https://", "")}`),

    ...ogImageTags(LOGO_FULL_URL),
    metaName("og:url", `${SITE_URL}/`),
    metaProperty("og:locale", "zh_CN"),
    metaProperty("og:type", "website"),

    metaProperty("og:title", `${SITE_TITLE} - 数据库/微服务/Kubernetes/Docker 等全站资源`),
    metaName("og:description", "系统化学习 Golang 全栈：数据库、微服务、Kubernetes、Docker、CI/CD、分布式与中间件等核心知识与实践。"),
    metaName("twitter:card", "summary"),
    metaName("twitter:title", SITE_TITLE),
    metaName("twitter:description", "Golang 全栈开发从基础到架构的系统资源集合。"),
    metaName("twitter:image:alt", "golangguide"),

    ["link", { rel: "apple-touch-icon", sizes: "180x180", href: "/apple-touch-icon.png" }],
    ["link", { rel: "icon", type: "image/png", sizes: "32x32", href: "/favicon-32x32.png" }],
    ["link", { rel: "icon", type: "image/png", sizes: "16x16", href: "/favicon-16x16.png" }],
    ["link", { rel: "manifest", href: "/site.webmanifest" }],
    ["link", { rel: "mask-icon", href: "/safari-pinned-tab.svg", color: THEME_COLOR }],
    ["link", { rel: "shortcut icon", href: "/favicon.ico" }],
    metaName("msapplication-TileColor", THEME_COLOR),
    metaName("msapplication-config", "/browserconfig.xml"),
    metaName("theme-color", "#1755F4"),
  ],
  plugins: [
    tocPlugin({
      // 配置项
    }),
    ...(process.env.NODE_ENV === 'production' ? [googleAnalyticsPlugin({ id: GA_ID })] : []),
  ],
  theme,

  // Enable it with pwa
  shouldPrefetch: false,
});
