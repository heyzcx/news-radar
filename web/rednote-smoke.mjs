import { preview } from "vite";
import { chromium } from "playwright-core";
import assert from "node:assert/strict";
const server = await preview({
  preview: { host: "127.0.0.1", port: 4188, strictPort: true },
});
let browser;
try {
  browser = await chromium.launch({ channel: "chrome" });
  const p = await browser.newPage();
  p.setDefaultTimeout(4500);
  const base = "http://127.0.0.1:4188/";
  const hot = await (await p.request.get(base + "data/hot.json")).json();
  const archived = hot.boards.find((b) => b.key === "xiaohongshu");
  if (!archived) throw Error("Enable xiaohongshu before testing");
  archived.updated_at = new Date(Date.now() - 86400000).toISOString();
  archived.items[0].category = "日榜";
  await p.route("**/data/hot.json", (r) => r.fulfill({ json: hot }));
  for (const test of [
    "empty",
    "expired",
    "frozen",
    "shuffled",
    "duplicate",
    "fresh",
  ]) {
    const items = Array.from({ length: 15 }, (_, i) => ({
      title: "模拟热搜" + i,
      url: "https://www.xiaohongshu.com/search_result?keyword=" + i,
      hot: 1000 - i,
    }));
    if (test === "duplicate") items[1].title = items[0].title;
    if (test === "frozen" || test === "shuffled") {
      items[0].title = "用万能旅行拍照姿势美美出片";
      items[0].hot = 9475000;
      items[1].title = "耗时三年拍下古诗词里的中国";
      items[1].hot = 9348000;
      if (test === "shuffled") items.reverse();
    }
    const path = "**/hot-search-crawler/latest.json";
    await p.route(path, (r) =>
      r.fulfill({
        headers: { "Access-Control-Allow-Origin": "*" },
        json: {
          boards:
            test === "empty"
              ? []
              : [
                  {
                    platform: "xiaohongshu",
                    ok: true,
                    fetched_at: new Date(
                      Date.now() - (test === "expired" ? 10800000 : 0),
                    ).toISOString(),
                    items,
                  },
                ],
        },
      }),
    );
    await p.goto(base);
    const result = p.waitForResponse((r) =>
      r.url().includes("hot-search-crawler"),
    );
    await p.getByText("实时热点雷达", { exact: true }).click();
    await (await result).finished();
    const card = p.locator(".ranking").filter({ hasText: "小红书" }).first();
    if (test === "fresh")
      await card.getByText("模拟热搜0", { exact: true }).waitFor();
    else {
      await p.getByText("视频生活", { exact: false }).first().click();
      assert.equal(
        await card.locator(".row span").first().innerText(),
        archived.items[0].title,
      );
    }
    await p.unroute(path);
    console.log(test, "PASS");
  }
} finally {
  await browser?.close();
  await server.close();
}
