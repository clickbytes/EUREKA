async page=>{
 const url = page.url().split("#")[0];
 if (!url.startsWith("file:")) throw Error("Open the offline atlas first");
 await page.goto(url+"#R214-F03");
 const out=[];
 for (let width of [320,390,768,1280]){
  await page.setViewportSize({width,height:890});
  out.push(await page.evaluate(()=>{
   for(const node of document.querySelectorAll("article details"))node.open=true;
   const wide=[...document.querySelectorAll(".eq")].flatMap((b,i)=>b.scrollWidth>b.clientWidth+1 ? [[i,b.scrollWidth-b.clientWidth]]:[]);
   const broken=[...document.querySelectorAll("math")].filter(m=>!m.querySelector("annotation")||m.getBoundingClientRect().height<10);
   return {width:innerWidth,wide,broken:broken.length,scroll:document.body.scrollWidth}
  }));
 }
 await page.goto(url);
 await page.pdf({path:"print.pdf",format:"A4",margin:{left:"12mm",right:"12mm",top:"15mm",bottom:"15mm"}});
 return out;
}
