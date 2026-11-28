const assert = require("node:assert/strict");
const puppeteer = require(process.env.PUPPETEER_MODULE || "puppeteer");
const base = process.argv[2];
if (!base) throw new Error("Provide private candidate URL");
(async () => {
    const browser = await puppeteer.launch({
        executablePath: process.env.CHROME_PATH || undefined,
        headless: true,
        args: ["--disable-dev-shm-usage", "--no-sandbox"]
    });
    try {
        for (const [label, viewport, ua] of [
            ["desktop", {width:1366,height:900}, null],
            ["mobile", {width:390,height:844,isMobile:true,hasTouch:true},
             "Mozilla/5.0 (iPhone; CPU iPhone OS 17_0 like Mac OS X) AppleWebKit/605.1.15 (KHTML, like Gecko) Version/17.0 Mobile/15E148 Safari/604.1"]
        ]) {
            const page = await browser.newPage();
            await page.setViewport(viewport);
            if (ua) await page.setUserAgent(ua);
            const errors = [];
            const observed = {};
            page.on("pageerror", e => errors.push(e.message));
            page.on("response", r => {
                const path = new URL(r.url()).pathname;
                if (["/api/v3/exchangeInfo", "/config/web/v1"].includes(path)) observed[path] = r.status();
            });
            await page.goto(base, {waitUntil:"domcontentloaded",timeout:20000});
            await page.waitForSelector('[data-testid="empty-market"]',{timeout:20000});
            const text = await page.$eval('[data-testid="empty-market"]', e => e.innerText);
            assert.match(text,/MetaBank Exchange/);
            assert.match(text,/هنوز بازاری ثبت نشده است|No markets registered yet/);
            assert.equal(observed["/api/v3/exchangeInfo"],200);
            assert.equal(observed["/config/web/v1"],200);
            assert.deepEqual(errors,[]);
            assert.equal(await page.evaluate(()=>document.documentElement.scrollWidth <= window.innerWidth+1),true);
            await page.click('[data-testid="empty-market"] button');
            await page.waitForSelector('[data-testid="empty-market"]',{timeout:15000});
            console.log("PASS",label,"actual empty market, HTTP 200 APIs, refresh, no overflow or JS error");
            await page.close();
        }
    } finally {await browser.close();}
})().catch(e=>{console.error(e);process.exitCode=1;});
