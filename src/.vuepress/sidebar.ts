import { sidebar } from "vuepress-theme-hope";
import { buildSidebar } from "./helpers.js";

export default sidebar(
  buildSidebar([
    { path: "golang", text: "golang知识体系" },
    { path: "计算机基础", text: "计算机基础" },
    { path: "架构", text: "架构" },
    { path: "训练营", text: "训练营" },
    { path: "中间件", text: "中间件" },
  ]),
);
