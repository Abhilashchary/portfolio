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

test('theme follows system and persists manual selection',async({page})=>{await page.emulateMedia({colorScheme:'light'});await page.goto('http://127.0.0.1:8000');await expect(page.locator('#theme-select')).toHaveValue('auto');expect(await page.locator('html').evaluate(e=>getComputedStyle(e).colorScheme)).toBe('light');await page.locator('#theme-select').selectOption('dark');await page.reload();await expect(page.locator('html')).toHaveAttribute('data-theme','dark');await page.locator('#theme-select').selectOption('auto');expect(await page.locator('html').evaluate(e=>getComputedStyle(e).colorScheme)).toBe('light')});
