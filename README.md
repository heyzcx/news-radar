# 讯屿 · News Radar

静态资讯站，Python 独立采集，浏览器只读公开数据。Python 3.12、Node.js 24 或更新版本，在项目根目录运行。

## 本地启动

Windows PowerShell 一键安装、更新、检查、构建并启动预览。

```powershell
powershell -ExecutionPolicy Bypass -File .\run.ps1
```

已有构建时直接运行 `npm --prefix web run preview`。开发模式使用 `npm --prefix web run dev`。按 Ctrl+C 停止。macOS / Linux 可执行以下命令。

```sh
python3 -m venv .venv
. .venv/bin/activate
python -m pip install -r pipeline/requirements.txt
python -X utf8 pipeline/main.py
python -X utf8 pipeline/check.py
cd web
npm ci
npm run build
npm run preview
```

## 编辑与数据

复制根目录 .env.example 为 .env，使用不加引号的 KEY=value。环境变量优先。设置 GEMINI_API_KEY 即可启用 Gemini，默认 gemini-flash-lite-latest，可用 GEMINI_MODEL 修改。也可留空 Gemini，设置 OPENAI_API_KEY、OPENAI_BASE_URL（含 /v1）、OPENAI_MODEL。只向配置的模型发送候选条目 ID、标题与摘录。密钥只供 Python 使用，不要放入 web。SITE_URL 是 RSS 频道首页，未填时使用首篇原文链接。

按各源排名轮流取材，清理追踪参数，标题相似度超过 0.83 去重。模型对前 30 条候选评分，再为入选稿件撰写导语和双语摘要。通常最低 7 分，每类上限 3 条，每源上限 2 条，最多 10 条。无有效模型结果时使用排名、信息量与主题规则，若全部低于阈值则保留一条。首期已在 pipeline/briefs.json 按文章 ID 附上中英摘要。其他无密钥稿件仅提供双语主题提示与原文摘录，不做全文翻译。

每源请求超时 8 秒，成功缓存 15 分钟，失败指数退避至多 6 小时。依次复用本机缓存、上次 hot.json 和 pipeline/seed.json 中的真实样本。无快照的失败源单独跳过。RSS 不伪造热度，hot_score 为 null。热榜与日报为定时快照，页面重新加载时读取。数据路径均相对 web/public/data，订阅地址为站点根路径追加 data/rss.xml。

- 仅刷新热榜用 `python -X utf8 pipeline/main.py --hot`。首次无日报会补建。完整运行覆盖同一天的日报，保留其他日期。
- 在 .env 设置 `DISABLED_SOURCES=kr,tc` 即可隐藏相应采集源，去掉名字即可恢复。增加 RSS 只需复制 pipeline/sources/sspai.py 为新的英文文件名，修改 NAME、分类和 URL，脚本会自动发现。JSON 适配器参考 v2ex.py。删除适配器文件即可移除该源。前端勾选只影响浏览器。
- 断网测试用 `python -X utf8 pipeline/test_offline.py`。构建后在 web 下执行 `node smoke.mjs`，需要本机安装 Chrome，测试自动关闭浏览器与临时服务。

## GitHub Pages

1. 将项目推送到 GitHub 公开仓库默认分支。在 Settings → Pages → Build and deployment 选择 GitHub Actions。允许 Actions 写入默认分支，工作流会提交数据以保留历史。若启用了分支保护，需允许此写入。
2. 可选，在 Settings → Secrets and variables → Actions → Secrets 新增 GEMINI_API_KEY 或 OPENAI_API_KEY。模型名、兼容接口地址及 DISABLED_SOURCES 放在 Variables。模型用量和费用取决于供应商。
3. 在 Actions → Update and deploy → Run workflow 首次发布。之后按 UTC 每偶数小时第 5 分钟刷新热榜，每天 UTC 23:30（北京时间次日 07:30）生成日报。GitHub 的定时执行可能延迟。

也可在 Vercel 导入仓库，Root Directory 选 web，构建 npm run build，输出 dist。只用 Vercel 时需另行运行采集并推送数据，随附工作流依赖 Pages 已启用。

### 当前发布状态

[线上站点](https://heyzcx.github.io/news-radar/) 由 [Update and deploy](https://github.com/heyzcx/news-radar/actions/workflows/update-and-deploy.yml) 自动发布。北京时间每个偶数小时的第 5 分钟刷新热榜，每天 07:30 生成日报。

### 国内榜单说明

36氪使用 www.36kr.com/feed，按 RSS 顺序展示。知乎使用公开问题热榜，B 站使用搜索热词榜，热度取 heat_score。微博、抖音通过 [solarhell/hot-search-crawler](https://github.com/solarhell/hot-search-crawler) 的公开榜单同步，展示上游采集时间和原平台链接。优先使用 Pages 快照，失败时读取小时归档。超过 6 小时的上游榜单不作为新数据，改用本地历史快照。五个来源的开关名称分别为 kr、zhihu、bilibili、weibo、douyin。

### 雷达分类与新增来源

雷达按全网热搜、综合新闻、视频生活、国内科技和国际科技分组。每张卡片默认展示前六名，搜索会匹配整张榜单并保留原排名。新增适配器可在 web/src/main.tsx 的 groups 指定分组，未配置的归入其他。

百度热搜（baidu）、今日头条（toutiao）、腾讯新闻（tencent）读取平台热榜，澎湃新闻（thepaper）按平台热门顺序展示点赞数。小红书（xiaohongshu）使用同一公开热榜项目，优先取近期快照，缺失时读取北京时间当日汇总，标明日榜归档与最后观测时间。再失败则保留历史快照。不同平台的指标仅用于站内各自榜单。

### 社区榜单与小红书时效

新增百度贴吧热议（tieba）、豆瓣小组讨论精选（douban）、虎扑步行街（hupu），分别显示讨论、喜欢和回复数。快手（kuaishou）与掘金（juejin）同步 [website-hot-hub](https://github.com/cxyfreedom/website-hot-hub) 公开排名，保留采集时间与原站链接。

小红书优先使用两小时内的有效公开快照，拒绝已知冻结榜单。快照缺失时使用 [XTikAPI 公开日榜](https://xtikapi.com/zh/trends/xiaohongshu) 并显示实际日期，超过 30 小时或无法读取则保留历史快照。无需付费密钥。打开雷达且未隐藏小红书时，页面每五分钟检查一次公开榜单，仅用较新的有效排名替换当前结果。lovejym.com 的 /news/data/rednote.json 由 Cloudflare Worker 从 solarhell 的公开 latest.json 中筛选小红书，缓存五分钟；其他域名直接读取公开 JSON。构建后可在 web 运行 node rednote-smoke.mjs 测试空榜、过期、冻结和恢复场景。

### 分钟级刷新和综合新闻

综合新闻增加网易新闻热门（netease）、凤凰新闻热点（ifeng）和财联社热门文章（cls，显示阅读数）。静态采集优先请求掘金文章热榜与快手首页，快手直采不可用时尝试 [米给热榜](https://hot.migei.com/) 半小时内的排名，再使用公开存档。小红书在没有近期有效榜单时，对比 XTikAPI 与 [OneFeedAPI](https://onefeedapi.com/zh/tools/hot-search/xiaohongshu/) 的公开日榜，保留较新的采集结果。日榜按实际采集时间标注。

主站在雷达可见时每五分钟分别检查 data/kuaishou.json、data/juejin.json 与 data/rednote.json。接口由 lovejym-home Worker 提供，独立于 GitHub Pages 的静态构建。隐藏来源不会发请求，空响应不会覆盖旧榜。每张卡片的采集时间反映该榜实际数据，页面顶部时间是整包静态数据的构建基准。五分钟是检查间隔，来源可能较慢或限流。

### 财经与新闻

综合新闻包含新浪新闻首页要闻（sina）。[财经雷达](https://lovejym.com/news/#finance) 可按以下分组筛选，支持按平台、标题、股票代码检索和隐藏来源。

| 分类 | 平台及配置名 |
| --- | --- |
| 财经快讯 | 金十数据 jin10、界面新闻 jiemian |
| 财经要闻 | 财联社 cls、华尔街见闻 wallstreetcn、证券时报 stcn、每日经济新闻 nbd、东方财富 eastmoney |
| 市场人气 | 同花顺 ths、雪球 xueqiu |

界面新闻优先读取财经速览，若不可用则从移动版快报中按财经关键词筛选。同花顺展示 A 股小时榜，雪球优先读取 [Toupage 公开快照](https://www.toupage.com/trend/xueqiu)，保留上游时间、股票代码、热度和个股链接。若快照超过六小时或有效股票不足五只，尝试 [NoobClaw 日榜](https://noobclaw.com/cn/hot-topics/)，仅标示日期并链接至站内搜索。热度只反映各平台关注度。静态采集按原定时任务执行，每两小时一次。

小红书和雪球均拒绝较旧结果覆盖已有榜单。小红书额外拒绝重复项和多条标题与热度吻合的已知冻结榜单，即使排名发生变化。构建完成后在 web 目录运行 `node finance-smoke.mjs` 检查本地财经视图，传入以斜杠结尾的网站地址可检查线上版本。
