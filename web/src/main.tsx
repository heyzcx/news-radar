import { useState, useEffect } from "react";
import { createRoot } from "react-dom/client";
import {
  Waves,
  Search,
  Sun,
  Moon,
  Rss,
  Bookmark,
  ArrowUpRight,
  CalendarDays,
  SlidersHorizontal,
  Radar,
  Newspaper,
  Clock3,
  Languages,
  ChevronDown,
} from "lucide-react";
import "./style.css";

type Story = {
  id: string;
  title: string;
  url: string;
  source: string;
  category: string;
  summary_raw: string;
  published_at?: string;
  hot_score: number | null;
};
type PickStory = Story & {
  zh: string;
  en: string;
  tags: string[];
  score: number;
};
type Digest = {
  date: string;
  intro: string;
  mode: string;
  updated_at: string;
  items: PickStory[];
};
type Board = {
  origin?: "direct" | "hub" | "migei" | "onefeed" | "noobclaw" | "toupage";
  name: string;
  key: string;
  status: string;
  updated_at: string;
  items: Story[];
};
type Hot = { updated_at: string; boards: Board[] };
function saved<T>(key: string, initial: T) {
  const [value, set] = useState<T>(() => {
    try {
      return JSON.parse(localStorage.getItem(key) ?? "null") ?? initial;
    } catch {
      return initial;
    }
  });
  useEffect(() => {
    try {
      localStorage.setItem(key, JSON.stringify(value));
    } catch {}
  }, [key, value]);
  return [value, set] as const;
}
async function load(path: string) {
  const res = await fetch("./data/" + path + ".json", { cache: "no-cache" });
  if (!res.ok) throw Error(path);
  return res.json();
}
const time = (s: string) =>
  new Date(s).toLocaleString("zh-CN", {
    timeZone: "Asia/Shanghai",
    month: "2-digit",
    day: "2-digit",
    hour: "2-digit",
    minute: "2-digit",
    hour12: false,
  });
const metrics: Record<string, string> = {
  kuaishou: "热榜顺序",
  juejin: "热榜顺序",
  douban: "喜欢",
  tieba: "讨论",
  hupu: "回复",
  netease: "热门顺序",
  ifeng: "热点顺序",
  sina: "首页要闻",
  jin10: "中文快讯",
  eastmoney: "财经要闻",
  xueqiu: "热门股",
  ths: "A股小时热度",
  stcn: "要闻推荐",
  nbd: "重磅原创",
  jiemian: "财经速览",
  cls: "阅读",
  baidu: "热度",
  toutiao: "热度",
  xiaohongshu: "热度",
  tencent: "热度",
  thepaper: "点赞",
  hn: "积分",
  v2ex: "回复",
  zhihu: "热度",
  weibo: "热度",
  douyin: "热度",
  bilibili: "热搜热度",
};
const compact = new Intl.NumberFormat("zh-CN", {
  notation: "compact",
  maximumFractionDigits: 1,
});
const colors: Record<string, string> = {
  快手: "#ef5c15",
  百度贴吧: "#3561ef",
  豆瓣: "#159659",
  虎扑: "#be1b36",
  掘金: "#1e80ff",
  网易新闻: "#db3036",
  凤凰新闻: "#cc621b",
  新浪新闻: "#df3941",
  华尔街见闻: "#235384",
  金十数据: "#bd7617",
  东方财富: "#ed5922",
  雪球: "#087cd0",
  同花顺: "#d73035",
  界面新闻: "#e56722",
  证券时报: "#2355a0",
  每日经济新闻: "#aa2438",
  财联社: "#28569e",
  百度热搜: "#3455ef",
  今日头条: "#e83a34",
  小红书: "#ff2442",
  腾讯新闻: "#1676e8",
  澎湃新闻: "#1d2935",
  知乎: "#1269ed",
  微博: "#e33824",
  抖音: "#14141d",
  B站: "#e85688",
  "36氪": "#1478ee",
  "Hacker News": "#ef702a",
  少数派: "#d74a41",
  TechCrunch: "#11a353",
  IT之家: "#dc3749",
  "GitHub Blog": "#293445",
  V2EX: "#577aa8",
  "The Verge": "#7547ee",
  "Ars Technica": "#e95e28",
};
function Source({ name }: { name: string }) {
  return (
    <strong className="flex items-center gap-2">
      <i style={{ background: colors[name] || "#168a79" }}>
        {(
          {
            快手: "快",
            百度贴吧: "贴",
            豆瓣: "豆",
            虎扑: "虎",
            掘金: "掘",
            网易新闻: "易",
            凤凰新闻: "凤",
            新浪新闻: "新",
            华尔街见闻: "见",
            金十数据: "金",
            东方财富: "东",
            雪球: "雪",
            财联社: "财",
            百度热搜: "百",
            今日头条: "头",
            小红书: "红",
            腾讯新闻: "腾",
            澎湃新闻: "澎",
            知乎: "知",
            微博: "微",
            抖音: "抖",
            B站: "B",
            "36氪": "氪",
            "Hacker News": "Y",
            "GitHub Blog": "GH",
            TechCrunch: "TC",
            IT之家: "IT",
            "The Verge": "V",
            少数派: "少",
          } as Record<string, string>
        )[name] || name.slice(0, 2)}
      </i>
      {name}
    </strong>
  );
}
function Landscape() {
  return (
    <svg
      className="art"
      viewBox="0 0 600 220"
      preserveAspectRatio="none"
      aria-hidden
    >
      <defs>
        <linearGradient id="fade">
          <stop stopColor="white" stopOpacity="0" />
          <stop offset=".37" stopColor="white" />
        </linearGradient>
        <mask id="m">
          <rect width="600" height="220" fill="url(#fade)" />
        </mask>
      </defs>
      <g mask="url(#m)">
        <circle cx="395" cy="86" r="47" fill="#ffc079" />
        <path
          fill="#acdace"
          d="M0 138L132 111 174 121 260 84 283 89 310 78 367 108 421 94 496 51 525 57 600 16V220H0Z"
        />
        <path
          fill="#69b6aa"
          d="M0 115L128 143 213 103 251 107 292 119 355 137 450 100 484 106 600 62V220H0Z"
        />
        <path
          fill="#268c83"
          d="M0 127L85 134 172 119 230 128 328 159 412 137 510 94 548 98 600 72V220H0Z"
        />
        <path fill="#c4e6da" d="M0 157H600V220H0Z" />
        {Array.from({ length: 23 }, (_, i) => (
          <path
            key={i}
            d={`M${230 + ((i * 47) % 210)} ${160 + i * 2.7}h${10 + ((i * 13) % 62)}`}
            stroke={i % 3 ? "#fff" : "#73b7ac"}
            opacity=".8"
          />
        ))}
        <path
          fill="#11685f"
          d="M0 138L115 146 252 169 305 185 199 187 356 220H0ZM600 94L481 147 404 165 535 166 385 208 600 195Z"
        />
        <path
          fill="#094d49"
          d="M600 132L540 163 474 177 503 181 331 220H600Z"
        />
        {Array.from({ length: 50 }, (_, i) => {
          const x = 465 + i * 3,
            y = 190 - (x - 465) * 0.32,
            h = 10 + ((i * 17) % 35);
          return (
            <path
              key={i}
              fill="#094d49"
              d={`M${x} ${y - h}l-5 ${h * 0.7}h2l-5 ${h * 0.4}h16l-5 -${h * 0.4}h2Z`}
            />
          );
        })}
        <path
          d="M256 57q7 -1 11 5q3 -8 11 -9M293 40q6 0 8 4q3 -6 9 -6M307 67q4 0 6 3q2 -4 6 -5"
          fill="none"
          stroke="#16645f"
          strokeWidth="2"
        />
      </g>
    </svg>
  );
}
const finance: Record<string, string[]> = {
  财经快讯: ["jin10", "jiemian"],
  财经要闻: ["cls", "wallstreetcn", "stcn", "nbd", "eastmoney"],
  市场人气: ["ths", "xueqiu"],
};
const groups: Record<string, string[]> = {
  全网热搜: ["baidu", "weibo", "zhihu"],
  综合新闻: ["toutiao", "tencent", "thepaper", "netease", "ifeng", "sina"],
  财经: Object.values(finance).flat(),
  视频生活: ["xiaohongshu", "douyin", "kuaishou", "bilibili"],
  社区讨论: ["tieba", "douban", "hupu", "v2ex"],
  国内科技: ["kr", "ithome", "sspai", "juejin"],
  国际科技: ["hn", "github", "tc", "verge", "arstechnica"],
};
const order = Object.values(groups).flat();
function category(key: string) {
  return Object.keys(groups).find((g) => groups[g].includes(key)) ?? "其他";
}
function Ranking({
  board: b,
  match,
  query,
}: {
  board: Board;
  match: (r: Story) => boolean;
  query: string;
}) {
  const [expanded, toggle] = useState(false);
  const list = b.items
    .map((r, i) => ({ r, rank: i + 1 }))
    .filter(({ r }) => match(r));
  const hub = b.origin !== "direct" && ["juejin", "kuaishou"].includes(b.key);
  const snapshot = b.origin === "toupage";
  const stocks = b.key === "xueqiu" && !snapshot;
  const section = Object.keys(finance).find((k) => finance[k].includes(b.key));
  const shared =
    snapshot ||
    stocks ||
    hub ||
    ["weibo", "douyin", "xiaohongshu"].includes(b.key);
  const archive = stocks || b.items[0]?.category === "日榜";
  const label =
    b.status === "fallback"
      ? "历史快照"
      : archive
        ? "日榜归档"
        : shared
          ? b.origin === "migei"
            ? "聚合热榜"
            : "公开快照"
          : b.status === "cached"
            ? "缓存"
            : b.origin === "direct"
              ? "平台直采"
              : "已抓取";
  const full = expanded || !!query.trim();
  return (
    <article className="ranking">
      <div className="flex items-center justify-between">
        <Source name={b.name} />
        <span className="groupname">{section ?? category(b.key)}</span>
      </div>
      <small className="rankmeta">
        <time>{stocks ? b.updated_at.slice(0, 10) : time(b.updated_at)}</time> ·{" "}
        {shared ? (
          <a
            href={
              snapshot
                ? "https://www.toupage.com/trend/xueqiu"
                : stocks
                  ? "https://noobclaw.com/cn/hot-topics/" +
                    b.updated_at.slice(0, 10) +
                    "/"
                  : b.origin === "migei"
                    ? "https://hot.migei.com/"
                    : b.origin === "onefeed"
                      ? "https://onefeedapi.com/zh/tools/hot-search/xiaohongshu/"
                      : hub
                        ? "https://github.com/cxyfreedom/website-hot-hub"
                        : archive
                          ? "https://xtikapi.com/zh/trends/xiaohongshu"
                          : "https://github.com/solarhell/hot-search-crawler"
            }
            target="_blank"
            rel="noreferrer"
            title="查看榜单来源"
          >
            {label} ↗
          </a>
        ) : (
          label
        )}{" "}
        ·{" "}
        {snapshot
          ? "热门股热度"
          : b.key === "wallstreetcn"
            ? b.items[0]?.hot_score != null
              ? "日榜阅读"
              : "首页资讯"
            : b.key === "kuaishou" && b.items.some((r) => r.hot_score != null)
              ? "热度"
              : (metrics[b.key] ?? "订阅顺序")}
      </small>
      {list.slice(0, full ? list.length : 6).map(({ r, rank }) => (
        <a
          key={r.id}
          title={r.title}
          href={r.url}
          className="row"
          target="_blank"
          rel="noreferrer"
        >
          <em data-rank={rank}>{rank}</em>
          <span>{r.title}</span>
          {section === "财经快讯" && r.published_at && (
            <small title={r.published_at}>
              {b.key === "jin10"
                ? r.published_at.slice(11, 16)
                : time(r.published_at).slice(-5)}
            </small>
          )}
          {r.hot_score != null && (
            <small title={r.hot_score.toLocaleString()}>
              {compact.format(r.hot_score)}
            </small>
          )}
        </a>
      ))}
      {!query.trim() && list.length > 6 && (
        <button
          className="expand"
          aria-expanded={expanded}
          onClick={() => toggle(!expanded)}
        >
          {expanded ? "收起榜单" : "查看全部 " + list.length + " 条"}
          <ChevronDown />
        </button>
      )}
    </article>
  );
}
const frozen = new Map([
  ["用万能旅行拍照姿势美美出片", 9475000],
  ["耗时三年拍下古诗词里的中国", 9348000],
  ["我拍到了海鸥雨", 9032000],
  ["超日常美食教程速来get", 8860000],
  ["定格这一刻的日照金山", 8711000],
  ["你可以永远相信赛里木湖的美景", 7831000],
]);
async function recentRedNote(): Promise<Board | undefined> {
  const url = ["lovejym.com", "www.lovejym.com"].includes(location.hostname)
    ? "./data/rednote.json"
    : "https://solarhell.github.io/hot-search-crawler/latest.json";
  const response = await fetch(url, {
    signal: AbortSignal.timeout(8000),
    credentials: "omit",
    referrerPolicy: "no-referrer",
  });
  if (!response.ok) return;
  type Snapshot = {
    platform: string;
    ok: boolean;
    fetched_at: string;
    items: { title: string; url: string; hot: number }[];
  };
  const data: { boards: Snapshot[] } = await response.json();
  const board = data.boards.find((b) => b.platform === "xiaohongshu" && b.ok);
  if (!board) return;
  const age = Date.now() - Date.parse(board.fetched_at);
  if (!Number.isFinite(age) || age < -300000 || age >= 7200000) return;
  const items = board.items
    .filter(
      (r) =>
        typeof r.title === "string" &&
        r.title.trim() &&
        r.url.startsWith("https://www.xiaohongshu.com/search_result?") &&
        Number.isFinite(r.hot),
    )
    .slice(0, 15)
    .map((r) => ({
      id: r.url,
      url: r.url,
      title: r.title,
      source: "小红书",
      category: "热搜",
      summary_raw: "",
      hot_score: r.hot,
    }));
  if (
    items.length < 5 ||
    new Set(items.map((r) => r.id)).size !== items.length ||
    new Set(items.map((r) => r.title)).size !== items.length ||
    items.filter((r) => frozen.get(r.title) === r.hot_score).length >= 2
  )
    return;
  return {
    name: "小红书",
    key: "xiaohongshu",
    updated_at: board.fetched_at,
    status: "live",
    items,
  };
}
async function currentRank(key: string): Promise<Board | undefined> {
  if (key === "xiaohongshu") return recentRedNote();
  if (!["lovejym.com", "www.lovejym.com"].includes(location.hostname)) return;
  const response = await fetch("./data/" + key + ".json", {
    signal: AbortSignal.timeout(8000),
    credentials: "omit",
  });
  if (!response.ok) return;
  const data: {
    items: { title: string; url: string }[];
    updated_at: string;
    origin?: string;
  } = await response.json();
  const age = Date.now() - Date.parse(data.updated_at);
  if (!Number.isFinite(age) || age < -300000 || age > 1800000) return;
  const ks = key === "kuaishou",
    mirror = ks && data.origin === "migei";
  const prefix = ks
    ? mirror
      ? "https://www.kuaishou.com/search/video?keyword="
      : "https://www.kuaishou.com/short-video/"
    : "https://juejin.cn/post/";
  const name = ks ? "快手" : "掘金";
  const items = data.items
    .filter(
      (r) =>
        r.url.startsWith(prefix) &&
        typeof r.title === "string" &&
        r.title.trim(),
    )
    .slice(0, 15)
    .map((r) => ({
      ...r,
      source: name,
      id: r.url,
      category: ks ? "视频" : "开发",
      hot_score: null,
      summary_raw: "",
    }));
  if (items.length < 5 || new Set(items.map((r) => r.id)).size !== items.length)
    return;
  return {
    key,
    name,
    updated_at: data.updated_at,
    origin: mirror ? "migei" : "direct",
    items,
    status: "live",
  };
}
function App() {
  const [group, choose] = useState(
    location.hash === "#finance" ? "财经" : "全部",
  );
  const [segment, setSegment] = useState("全部财经");
  const [dark, theme] = saved("dark", false),
    [marks, save] = saved<PickStory[]>("marks", []),
    [hidden, hide] = saved<string[]>("hidden", []);
  const [hot, H] = useState<Hot>(),
    [digest, D] = useState<Digest>(),
    [dates, I] = useState<string[]>([]),
    [date, change] = useState("latest");
  const [radar, R] = useState(location.hash === "#finance"),
    [query, Q] = useState(""),
    [lang, L] = saved("language", "中文"),
    [only, O] = useState(false),
    [settings, S] = useState(false),
    [error, E] = useState(false);
  useEffect(() => {
    let active = true;
    E(false);
    Promise.all([load("hot"), load("digest/index"), load("digest/" + date)])
      .then(([h, i, d]) => {
        if (active) {
          H(h);
          I(i);
          D(d);
        }
      })
      .catch(() => active && E(true));
    return () => {
      active = false;
    };
  }, [date]);
  useEffect(() => {
    if (radar && group === "财经") history.replaceState(null, "", "#finance");
    else if (location.hash === "#finance")
      history.replaceState(null, "", location.pathname + location.search);
  }, [radar, group]);
  const enabled = radar
    ? ["xiaohongshu", "kuaishou", "juejin"]
        .filter(
          (k) => !hidden.includes(k) && hot?.boards.some((b) => b.key === k),
        )
        .join(",")
    : "";
  useEffect(() => {
    if (!enabled) return;
    let active = true;
    const sync = () => {
      if (document.hidden) return;
      for (const key of enabled.split(",")) {
        currentRank(key)
          .then((next) => {
            if (!active || !next) return;
            H(
              (prev) =>
                prev && {
                  ...prev,
                  boards: prev.boards.map((b) =>
                    b.key === key &&
                    Date.parse(next.updated_at) > Date.parse(b.updated_at)
                      ? next
                      : b,
                  ),
                },
            );
          })
          .catch(() => undefined);
      }
    };
    sync();
    const timer = setInterval(sync, 300000);
    document.addEventListener("visibilitychange", sync);
    return () => {
      active = false;
      clearInterval(timer);
      document.removeEventListener("visibilitychange", sync);
    };
  }, [enabled, date]);
  const match = (r: Story) =>
    [
      r.title,
      r.source,
      r.category,
      r.summary_raw,
      (r as PickStory).zh,
      (r as PickStory).en,
      (r as PickStory).tags,
    ]
      .join(" ")
      .toLowerCase()
      .includes(query.trim().toLowerCase());
  const cards = (only ? marks : digest?.items || []).filter(match);
  const available = (hot?.boards ?? [])
    .filter((b) => !hidden.includes(b.key) && b.items.some(match))
    .sort(
      (a, b) =>
        (order.indexOf(a.key) + 1 || 999) - (order.indexOf(b.key) + 1 || 999),
    );
  const tabs = [
    "全部",
    ...new Set([
      ...Object.keys(groups),
      ...available.map((b) => category(b.key)),
    ]),
  ];
  const financial = available.filter((b) => groups.财经.includes(b.key));
  const boards =
    group === "财经" && finance[segment]
      ? financial.filter((b) => finance[segment].includes(b.key))
      : available.filter((b) => group === "全部" || category(b.key) === group);
  const count = boards.reduce((n, b) => n + b.items.filter(match).length, 0);
  return (
    <div className={dark ? "dark" : ""}>
      <header>
        <div className="wrap flex items-center gap-5">
          <div className="brand">
            <Waves size={31} />
            讯屿
          </div>
          <nav>
            {["AI 每日精选", "实时热点雷达"].map((s, i) => (
              <button
                key={s}
                className={radar === !!i ? "active" : ""}
                onClick={() => R(!!i)}
              >
                {i ? <Radar /> : <Newspaper />}
                {s}
              </button>
            ))}
          </nav>
          <label className="search">
            <Search />
            <input
              placeholder="搜索资讯或来源"
              value={query}
              type="search"
              onChange={(e) => Q(e.target.value)}
            />
          </label>
          <button title="切换主题" onClick={() => theme(!dark)}>
            {dark ? <Sun /> : <Moon />}
          </button>
          <a title="RSS 订阅" href="./data/rss.xml">
            <Rss />
          </a>
        </div>
      </header>
      <main className="wrap">
        {error ? (
          <p>数据加载失败，请刷新重试。</p>
        ) : !digest || !hot ? (
          "正在加载…"
        ) : (
          <>
            <div className="flex justify-between items-center mb-4 flex-wrap gap-2">
              <span className="eyebrow">
                {radar ? "LIVE RADAR" : "DAILY BRIEF"} /{" "}
                {radar ? "热点看板" : "每日简报"}
              </span>
              <small>
                <Clock3 />
                更新于 {time(radar ? hot.updated_at : digest.updated_at)}{" "}
                北京时间
              </small>
            </div>
            {!radar ? (
              <>
                <section>
                  <Landscape />
                  <div className="relative">
                    <label className="date">
                      <CalendarDays />
                      {digest.date.replaceAll("-", " . ")}
                      <ChevronDown />
                      <select
                        aria-label="历史日期"
                        value={digest.date}
                        onChange={(e) => {
                          change(e.target.value);
                          O(false);
                        }}
                      >
                        {dates.map((d) => (
                          <option key={d}>{d}</option>
                        ))}
                      </select>
                    </label>
                    <h1>今日导语</h1>
                    <p>{digest.intro}</p>
                  </div>
                </section>
                <div className="bar">
                  <h2>
                    {only ? "我的收藏" : "精选资讯"} <em>{cards.length}</em>
                  </h2>
                  <button
                    className={only ? "accent" : ""}
                    onClick={() => O(!only)}
                  >
                    <Bookmark fill={only ? "currentColor" : "none"} />
                    收藏 {marks.length}
                  </button>
                  <div className="switch">
                    {["中文", "EN", "双语"].map((s) => (
                      <button
                        className={lang === s ? "on" : ""}
                        key={s}
                        onClick={() => L(s)}
                      >
                        {s}
                      </button>
                    ))}
                  </div>
                </div>
                {digest.mode === "curated" && (
                  <small className="mb-4">
                    <Languages />
                    规则精选 · 编辑双语摘要
                  </small>
                )}
                {digest.mode === "rules" && (
                  <small className="mb-4">
                    <Languages />
                    规则精选 · 双语主题提示，摘录保留原文
                  </small>
                )}
                <div className="grid md:grid-cols-2 gap-4">
                  {cards.map((r) => {
                    const marked = marks.some((x) => x.id === r.id);
                    return (
                      <article key={r.id}>
                        <div className="flex items-center gap-3">
                          <Source name={r.source} />
                          <span className="category">{r.category}</span>
                          <b className="ml-auto">★ {r.score}</b>
                          <button
                            title={marked ? "取消收藏" : "收藏文章"}
                            onClick={() =>
                              save(
                                marked
                                  ? marks.filter((x) => x.id !== r.id)
                                  : [r, ...marks],
                              )
                            }
                          >
                            <Bookmark fill={marked ? "currentColor" : "none"} />
                          </button>
                        </div>
                        <h3>
                          <a href={r.url} target="_blank" rel="noreferrer">
                            {r.title}
                          </a>
                        </h3>
                        {lang !== "EN" && <p>{r.zh}</p>}
                        {lang !== "中文" && <p>{r.en}</p>}
                        <footer>
                          {r.tags.map((t) => (
                            <span key={t}># {t}</span>
                          ))}
                          <a
                            className="ml-auto"
                            href={r.url}
                            target="_blank"
                            rel="noreferrer"
                          >
                            阅读原文
                            <ArrowUpRight />
                          </a>
                        </footer>
                      </article>
                    );
                  })}
                </div>
                {!cards.length && "暂无匹配的资讯或收藏"}
              </>
            ) : (
              <>
                <div className="bar">
                  <h2>实时热点雷达</h2>
                  <small className="total">
                    {boards.length} 个平台 · {count} 条
                  </small>
                  <button
                    className="manage"
                    aria-expanded={settings}
                    onClick={() => S(!settings)}
                  >
                    <SlidersHorizontal />
                    管理来源
                  </button>
                </div>
                {settings && (
                  <article className="flex-row! flex-wrap gap-4 mb-5">
                    {hot.boards.map((b) => (
                      <label key={b.key}>
                        <input
                          type="checkbox"
                          checked={!hidden.includes(b.key)}
                          onChange={() =>
                            hide(
                              hidden.includes(b.key)
                                ? hidden.filter((k) => k !== b.key)
                                : [...hidden, b.key],
                            )
                          }
                        />{" "}
                        {b.name}
                      </label>
                    ))}
                  </article>
                )}
                <div className="filters" aria-label="热点分类">
                  {tabs.map((t) => (
                    <button
                      key={t}
                      aria-pressed={t === group}
                      onClick={() => {
                        choose(t);
                        setSegment("全部财经");
                      }}
                    >
                      {t}
                      <span>
                        {t === "全部"
                          ? available.length
                          : available.filter((b) => category(b.key) === t)
                              .length}
                      </span>
                    </button>
                  ))}
                </div>
                {group === "财经" && (
                  <div className="finance-bar">
                    <div role="group" aria-label="财经细分">
                      {["全部财经", ...Object.keys(finance)].map((k) => (
                        <button
                          key={k}
                          aria-pressed={segment === k}
                          onClick={() => setSegment(k)}
                        >
                          {k}
                          <span>
                            {
                              financial.filter(
                                (b) =>
                                  !finance[k] || finance[k].includes(b.key),
                              ).length
                            }
                          </span>
                        </button>
                      ))}
                    </div>
                    <small>可搜索股票代码 · 热度按各平台口径统计</small>
                  </div>
                )}
                <div className="grid md:grid-cols-2 lg:grid-cols-3 gap-4 items-start">
                  {boards.map((b) => (
                    <Ranking
                      key={b.key}
                      board={b}
                      match={match}
                      query={query}
                    />
                  ))}
                </div>
                {!boards.length && "没有可显示的热榜，请调整搜索或管理来源。"}
              </>
            )}
          </>
        )}
      </main>
    </div>
  );
}
createRoot(document.getElementById("root")!).render(<App />);
