const {test,expect}=require('@playwright/test');
for(const width of [390,1366])test('portfolio at '+width,async({page})=>{
 await page.setViewportSize({width,height:800});
 await page.goto('http://127.0.0.1:8000');
 await expect(page.locator('#featured .project')).toHaveCount(9);
 await expect(page.locator('iframe[data-live-src]')).toHaveCount(8);
 expect(await page.evaluate(()=>document.documentElement.scrollWidth<=innerWidth+2)).toBeTruthy();
 await expect(page.locator('#resume-toggle')).toBeVisible();
 const frames=await page.locator('iframe').evaluateAll(xs=>xs.every(x=>!!x.title));expect(frames).toBeTruthy();
});
