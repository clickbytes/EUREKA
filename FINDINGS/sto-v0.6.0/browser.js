async page => {
  // Playwright CLI run-code. First open the downloaded sto.html locally.
  if (!page.url().startsWith("file:")) throw Error("Open the offline atlas first");
  const errors = [], result = {};
  const request = r => { if (!r.url().startsWith("file:")) errors.push(r.url()); };
  const error = e => errors.push(String(e));
  page.on("pageerror", error);
  page.on("request", request);
  const check = (ok, message) => { if (!ok) throw Error(message); };
  const button = page.locator("#tex-mode");
  await page.context().setOffline(true);
  try {
    await page.reload();
    const ids = await page.locator("article section").evaluateAll(nodes => nodes.map(n => n.id));
    check(ids.length === 170 && new Set(ids).size === 170, "Section count");
    result.steps = ids.length;
    result.widths = [];
    for (const width of [320, 390, 768, 1280]) {
      await page.setViewportSize({width, height: 900});
      const shape = await page.evaluate(() => {
        for (const item of document.querySelectorAll("article details")) item.open = true;
        const blocks = [...document.querySelectorAll(".eq")];
        const math = [...document.querySelectorAll("math")];
        return [innerWidth, document.body.scrollWidth, blocks.length, math.length,
          blocks.filter(b => b.scrollWidth > b.clientWidth + 1).length,
          math.filter(m => !m.querySelector("annotation") || m.getBoundingClientRect().height < 10).length];
      });
      check(shape.join() === [width,width,256,692,0,0].join(), "Math layout " + shape);
      await button.click();
      check(await page.locator(".eq pre").count() === 256, "Display sources");
      check(await page.locator(".inline-source").count() === 81, "Inline sources");
      await button.click();
      check(await page.locator(".eq pre, .inline-source").count() === 0, "Source mode reset");
      for (const [prefix, texts] of [["share", ["3/4", "6/7", "No fit"]],
                                    ["root", ["No fit", "Contact is excluded", "Fit exists"]]]) {
        for (const i of [0,2,1]) {
          await page.locator("#" + prefix + "-choices button").nth(i).click();
          const answer = await page.locator("#" + prefix + "-answer").innerText();
          check(answer.startsWith(texts[i]), prefix + " " + answer);
        }
      }
      const variants = ["Common only", "Both patterns", "Common only", "Common only", "Neither fits"];
      for (const i of [0,1,2,4,3]) {
        const choice = page.locator("#mask-choices button").nth(i);
        await choice.click();
        const value = await choice.innerText();
        const message = await page.locator("#mask-answer").innerText();
        check(message.startsWith("u = " + value + " · " + variants[i]), "Mask decision " + message);
      }
      check(await page.locator("#gate-plot .gate-grid i").count() === 15, "Gate count");
      result.widths.push(width);
    }
    await page.keyboard.press("Control+k");
    const query = page.locator("#query");
    const links = page.locator("#results a");
    for (const id of ids) {
      await query.fill(id.startsWith("R") ? id.replace("-", "/") : "R170/" + id);
      check(await links.count() === 1 && await links.first().getAttribute("href") === "#" + id, id);
    }
    const symbols = await page.locator("article section").evaluateAll(nodes => {
      const expected = {};
      for (const section of nodes) {
        for (const token of section.querySelectorAll("math mi:not([mathvariant=normal])")) {
          const key = token.textContent.normalize("NFKC");
          if (!/^[A-Za-zΑ-ω]$/u.test(key)) continue;
          const list = expected[key] ||= [];
          if (!list.includes(section.id)) list.push(section.id);
        }
      }
      return expected;
    });
    result.symbolHits = 0;
    for (const [letter, sections] of Object.entries(symbols)) {
      await query.fill(letter);
      const hits = await links.evaluateAll(nodes => nodes.map(a => a.hash.slice(1)));
      for (const id of sections) check(hits.includes(id), letter + " missing at " + id);
      result.symbolHits += sections.length;
    }
    await page.keyboard.press("Escape");
    check(errors.length === 0, errors.join());
    return result;
  } finally {
    await page.context().setOffline(false);
    page.off("request", request);
    page.off("pageerror", error);
  }
}
