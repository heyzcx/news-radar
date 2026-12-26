# 讯屿验收报告 · 2026-12-26

项目路径 B:\项目\新建文件夹（原路径不存在，已创建并初始化 Git）。

- pipeline/ 包含 main.py、sources/、ai_editor.py、seed.json、briefs.json 和检查脚本
- web/src/ 为 React + TypeScript + Tailwind 源码，web/dist/ 为 Vite 静态构建
- web/public/data/ 包含 hot.json、digest/latest.json、digest/2026-12-26.json、digest/index.json、rss.xml
- .github/workflows/update-and-deploy.yml 负责定时更新、保存历史和 Pages 发布

## 实测

成功抓取 8 源 99 条。Ars Technica 15、GitHub Blog 10、Hacker News 15、IT之家 15、少数派 10、TechCrunch 15、V2EX 9、The Verge 10。后续生成命中 15 分钟缓存。36氪返回 HTML，无历史快照，已跳过并记录。模拟全部 8 源和模型超时，快照恢复及规则筛选通过。

未配置模型密钥，首期 10 条按规则筛选，附根据素材补写的双语摘要。后续新稿无密钥时显示双语主题提示与原文摘录。未实测付费模型或远程发布。

Python 3.12.10 和 npm 依赖安装完成。4 份 JSON 及 RSS 解析和结构检查通过。TypeScript 与生产构建 0 错误，lucide-react 有两条 use client 打包提示。临时预览首页、热榜、最新日报、日期索引、RSS 均为 HTTP 200。Chrome 检查 1440、390、320 像素宽度无横向溢出，搜索、主题、收藏、来源偏好通过。测试浏览器和预览服务已关闭。

## 使用

本地预览运行 `npm.cmd --prefix web run preview`。完整更新运行 `powershell -ExecutionPolicy Bypass -File .\run.ps1`。

1. 推送到 GitHub 公开仓库，在 Pages 选择 GitHub Actions，手动运行一次 Update and deploy。
2. 可选配置 Actions Secret GEMINI_API_KEY，启用后续自动双语摘要。
