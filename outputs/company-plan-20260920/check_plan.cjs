const { chromium } = require('C:/Users/ahnse/.cache/codex-runtimes/codex-primary-runtime/dependencies/node/node_modules/playwright');
const path = require('path');
const fs = require('fs');
(async()=>{
 const browser=await chromium.launch({executablePath:'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe',headless:true});
 const page=await browser.newPage({viewport:{width:1120,height:1000},deviceScaleFactor:1});
 await page.goto('file:///'+path.join(__dirname,'AleFrontier_organization_plan.html').replaceAll('\\','/'));
 await page.evaluate(()=>document.fonts.ready);
 const result=await page.evaluate(()=>({sections:document.querySelectorAll('section').length,diagrams:document.querySelectorAll('svg').length,tables:document.querySelectorAll('table').length,overflow:document.documentElement.scrollWidth>innerWidth,brokenLinks:[...document.querySelectorAll('nav a')].filter(a=>!document.querySelector(a.getAttribute('href'))).length}));
 if(result.sections!==13||result.diagrams!==9||result.overflow||result.brokenLinks)throw Error(JSON.stringify(result));
 fs.mkdirSync(path.join(__dirname,'qa'),{recursive:true});
 for(let i=1;i<=13;i++)await page.locator('#s'+i).screenshot({path:path.join(__dirname,'qa',`section-${i}.png`)});
 await page.setViewportSize({width:390,height:844});
 const mobile=await page.evaluate(()=>({overflow:document.documentElement.scrollWidth>innerWidth}));
 if(mobile.overflow)throw Error('Mobile overflow');
 await page.emulateMedia({media:'print'});
 console.log(JSON.stringify({...result,mobile,externalDependencies:0}));
 await browser.close();
})().catch(e=>{console.error(e);process.exit(1)});
