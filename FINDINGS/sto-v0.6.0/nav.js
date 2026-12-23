async page => {
 const url = page.url().split("#")[0];
 if (!url.startsWith("file:")) throw Error("Open the offline atlas first");
 page.setDefaultTimeout(5000);const result=[];
 for(const width of [390,1280]){
  await page.setViewportSize({width,height:800});
  await page.goto(url);await page.screenshot({path:"ui"+width+".png"}); const ids=await page.locator("nav a").evaluateAll(links=>links.map(a=>a.hash.slice(1)));
  if(ids.length!==171||new Set(ids).size!==171)throw Error("wrong number of targets");
  for(const id of ids){
    if(!await page.locator("nav").isVisible())await page.locator(".jump a").click();
    const link=page.locator("nav a[href=\"#"+id+"\"]");
    if(!await link.isVisible()){const group=link.locator("xpath=ancestor::details[@class]"); if(!await group.locator(":scope > details").first().isVisible())await group.locator(":scope > summary").click();if(!await link.isVisible())await link.locator("xpath=ancestor::details[1]/summary").click();}
    await link.click();
    if(!page.url().endsWith("#"+id))throw Error(id);if(Math.abs(await page.locator("#"+id).evaluate(el=>el.getBoundingClientRect().top))>105&&id!=="sources")throw Error("misaligned "+id);
  }
  await page.keyboard.press("Control+k");
  await page.locator("#query").fill("R171/F05");
  if(await page.locator("#results a").count()!==1)throw Error("search");
  await page.keyboard.press("Enter");
  await page.waitForURL("**/sto.html#R171-F05");
  await page.locator("#search").click();
  await page.locator("#query").fill("gradient");
  if(!await page.locator("#results a").count())throw Error("term");
  await page.keyboard.press("Escape");
  for(const [x,y] of [[0.5,"1.1111"],[1,"0.5000"],[2,"0.6250"]]){await page.locator("#aspect").fill(String(x));if(!(await page.locator("#wall-value").textContent()).includes(y))throw Error("wall "+x)}
  await page.locator("#wall-plot").screenshot({path:"wall"+width+".png"});
  await page.locator("#R177-F05 details").evaluate(el=>el.open=false);
  await page.locator("#search").click();
  const sets=[];
  for(const symbol of ["v","V","W","P","E"]){
   await page.locator("#query").fill(symbol);
   const count=await page.locator("#results a").count();
   if(!count||count===170)throw Error(symbol);
   sets.push(await page.locator("#results a").evaluateAll(els=>els.map(el=>el.hash).join()));
  }
  if(sets[0]===sets[1])throw Error("symbol case");
  await page.locator("#query").fill("time-space");
  await page.locator("#results a[href=\"#R177-F05\"]").click();
  if(!await page.locator("#R177-F05 details").evaluate(el=>el.open))throw Error("hidden match");
  await page.locator(".jump a").click();
  await page.waitForFunction(()=>document.querySelector("#where").textContent==="Chapter index");
  await page.keyboard.press("Control+k");
  await page.locator("#query").fill("R199");
  if(await page.locator("#results a").count()!==5)throw Error("missing R199 steps");
  await page.locator("#query").fill("R190/F04");
  await page.keyboard.press("Enter");
  await page.waitForURL("**/sto.html#R190-F04");
  if(await page.locator("#R190-F04 details:not([open])").count())throw Error("hidden inverse");
  await page.keyboard.press("Control+k");
  await page.locator("#query").fill("R190/F05");
  await page.keyboard.press("Enter");
  await page.waitForURL("**/sto.html#R190-F05");
  await page.waitForFunction(()=>document.querySelector("#where").innerText.startsWith("R190/F05"));
  if(await page.evaluate(()=>document.documentElement.scrollWidth)!==width)throw Error("horizontal overflow");
  result.push([ids.length,width,await page.evaluate(()=>document.documentElement.scrollWidth)]);
 }
 return result;
}
