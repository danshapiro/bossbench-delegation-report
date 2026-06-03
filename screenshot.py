import asyncio
from playwright.async_api import async_playwright
import os

async def main():
    async with async_playwright() as p:
        browser = await p.chromium.launch()
        page = await browser.new_page(viewport={'width': 1280, 'height': 2000})
        url = 'file://' + os.path.abspath('/home/dan/code/bossbench-delegation-report/index.html')
        print(f"Navigating to: {url}")
        await page.goto(url, wait_until='networkidle')
        # Wait for charts to render
        await page.wait_for_timeout(2000)
        
        # Screenshot full page
        await page.screenshot(path='/home/dan/code/bossbench-delegation-report/screenshot.png', full_page=True)
        print("Screenshot saved to /home/dan/code/bossbench-delegation-report/screenshot.png")
        
        # Also screenshot individual sections
        sections = [
            ('header', 'header'),
            ('personas', '#personaGrid'),
            ('scatter', '#scatterChart'),
            ('histogram', '#histChart'),
            ('averages', '#avgChart'),
            ('table', '#resultsTable'),
            ('methodology', '.methodology-box'),
        ]
        
        for name, selector in sections:
            try:
                elem = await page.query_selector(selector)
                if elem:
                    await elem.screenshot(path=f'/home/dan/code/bossbench-delegation-report/screenshot_{name}.png')
                    print(f"Screenshot {name} saved")
            except Exception as e:
                print(f"Could not screenshot {name}: {e}")
        
        await browser.close()

asyncio.run(main())
