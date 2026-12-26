import { preview } from "vite";
import { chromium } from "playwright-core";
import assert from "node:assert/strict";
const server = await preview({
  preview: { host: "127.0.0.1", port: 4187, strictPort: true },
});
let browser;
try {
  const base = "http://127.0.0.1:4187/";
  for (const path of [
    "",
    "data/hot.json",
    "data/digest/latest.json",
    "data/digest/index.json",
    "data/rss.xml",
  ]) {
    const res = await fetch(base + path);
    console.log(path || "/", res.status);
    assert.equal(res.status, 200);
  }
  browser = await chromium.launch({ channel: "chrome" });
  const p = await browser.newPage();
  p.setDefaultTimeout(4000);
  const errors = [];
  p.on("pageerror", (e) => errors.push(e));
  await p.goto(base);
  await p.waitForSelector("article");
  await p.locator('[title="收藏文章"]').first().click();
  await p.getByText("双语", { exact: true }).click();
  await p.locator('[title="切换主题"]').click();
  await p.reload();
  await p.waitForSelector('.dark [title="取消收藏"]');
  await p.getByText("实时热点雷达", { exact: true }).first().click();
  await p.getByText("管理来源").click();
  const count = await p.locator("article strong").count();
  await p.locator("input[type=checkbox]").first().click();
  await p.reload();
  await p.getByText("实时热点雷达", { exact: true }).first().click();
  assert.equal(await p.locator("article strong").count(), count - 1);
  await p.locator("input[type=search]").fill("V2EX");
  assert.equal(await p.locator("article strong").count(), 1);
  await p.locator("input[type=search]").fill("");
  for (const view of ["实时热点雷达", "AI 每日精选"]) {
    await p.getByText(view, { exact: true }).first().click();
    for (const width of [1440, 390, 320]) {
      await p.setViewportSize({ width, height: 830 });
      assert(
        await p.evaluate(
          () => document.documentElement.scrollWidth <= innerWidth,
        ),
      );
    }
  }
  assert.deepEqual(errors, []);
  console.log("Chrome smoke OK");
} finally {
  await browser?.close();
  await server.close();
}
