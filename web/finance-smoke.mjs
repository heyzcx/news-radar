import { preview } from "vite";
import { chromium } from "playwright-core";
import assert from "node:assert/strict";
const server = process.argv[2]
  ? null
  : await preview({
      preview: { host: "127.0.0.1", port: 4189, strictPort: true },
    });
const base = process.argv[2] || "http://127.0.0.1:4189/";
let browser;
try {
  browser = await chromium.launch({ channel: "chrome" });
  const p = await browser.newPage();
  p.setDefaultTimeout(12000);
  const errors = [];
  p.on("pageerror", (e) => errors.push(e.message));
  const resp = await p.goto(base + "#finance");
  assert.equal(resp.status(), 200);
  const hot = await (await p.request.get(base + "data/hot.json")).json();
  const cards = p.locator(".ranking");
  await cards.first().waitFor();
  console.log(
    base,
    hot.updated_at,
    hot.boards.length,
    hot.boards.reduce((n, b) => n + b.items.length, 0),
  );
  const select = async (name) =>
    p.locator(".finance-bar button").filter({ hasText: name }).click();
  const sections = {
    财经快讯: ["jin10", "jiemian"],
    财经要闻: ["cls", "wallstreetcn", "stcn", "nbd", "eastmoney"],
    市场人气: ["ths", "xueqiu"],
  };
  assert.equal(await cards.count(), 9);
  for (const width of [1440, 820, 390, 320]) {
    await p.setViewportSize({ width, height: 850 });
    assert(
      await p.evaluate(
        () => document.documentElement.scrollWidth <= innerWidth,
      ),
      String(width),
    );
  }
  for (const [name, keys] of Object.entries(sections)) {
    await select(name);
    assert.equal(await cards.count(), keys.length);
    for (const key of keys) {
      const data = hot.boards.find((b) => b.key === key);
      const card = cards.filter({
        has: p.locator("strong").filter({ hasText: data.name }),
      });
      console.log(
        name,
        data.name,
        data.status,
        data.items.length,
        await card.locator(".rankmeta").innerText(),
      );
      assert.equal(
        await card.locator(".row").first().getAttribute("href"),
        data.items[0].url,
      );
      if (data.items.length > 6) await card.locator(".expand").click();
      assert.equal(await card.locator(".row").count(), data.items.length);
      if (key === "ths" || data.origin === "toupage") {
        const code = data.items[0].title.match(/[0-9]{6}/)[0];
        await p.locator("input[type=search]").fill(code);
        assert.equal(await card.locator(".row").count(), 1);
        await p.locator("input[type=search]").fill("");
      }
    }
  }
  await select("全部财经");
  await p.getByText("管理来源").click();
  await p.getByLabel("同花顺").uncheck();
  assert.equal(await cards.count(), 8);
  await p.reload();
  await cards.first().waitFor();
  assert.equal(await cards.count(), 8);
  await p.locator(".filters button").filter({ hasText: "视频生活" }).click();
  assert.equal(new URL(p.url()).hash, "");
  console.log(
    "小红书",
    await cards
      .filter({ hasText: "小红书" })
      .first()
      .locator(".rankmeta")
      .innerText(),
  );
  assert.deepEqual(errors, []);
  console.log("Finance PASS");
} finally {
  await browser?.close();
  await server?.close();
}
