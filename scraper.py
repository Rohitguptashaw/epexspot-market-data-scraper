import asyncio
import logging
import pandas as pd
from datetime import datetime, timedelta
from playwright.async_api import async_playwright

logging.basicConfig(level=logging.INFO)
logger = logging.getLogger(__name__)

class EpexScraper:
    def __init__(self):
        yesterday = (datetime.now() - timedelta(days=1)).strftime("%Y-%m-%d")
        self.url = (
            f"https://www.epexspot.com/en/market-results?"
            f"market_area=GB&delivery_date={yesterday}&modality=Continuous&product=30&data_mode=table"
        )

    def clean_data(self, text: str) -> str:
        return text.replace(',', '').replace('"', '').strip()

    async def run(self):
        async with async_playwright() as p:
            browser = await p.chromium.launch(headless=False, args=["--start-maximized"])
            context = await browser.new_context(no_viewport=True)
            page = await context.new_page()

            logger.info(f"Navigating to: {self.url}")
            await page.goto(self.url, wait_until="domcontentloaded")

            table_found = False
            while not table_found:
                # 1. Handle CAPTCHA
                if "confirm you are human" in (await page.content()).lower():
                    logger.warning("⚠️ CAPTCHA detected. PLEASE SOLVE IT.")
                    await page.wait_for_function(
                        "() => !document.body.innerText.toLowerCase().includes('confirm you are human')",
                        timeout=180000
                    )
                    await page.wait_for_load_state("networkidle")

                # 2. CLEAR COOKIE BANNER (Crucial Step)
                # We look for the button, click it, and wait for it to disappear
                try:
                    cookie_btn = page.get_by_role("button", name="Allow all cookies")
                    if await cookie_btn.is_visible(timeout=3000):
                        await cookie_btn.click()
                        logger.info("🍪 Cookie banner clicked.")
                        await asyncio.sleep(2) # Let the animation finish
                except:
                    pass

                # 3. Check for the table
                try:
                    # Give it 15 seconds to appear after cookie banner is gone
                    await page.locator("table").wait_for(state="visible", timeout=15000)
                    table_found = True
                    logger.info("✅ Table detected.")
                except:
                    logger.error("❌ Still waiting for table...")
                    retry = input("Table not found. Still trying? (y/n): ")
                    if retry.lower() != 'y':
                        await browser.close()
                        return

            # 4. Scrape logic (remains the same)
            rows = page.locator("table tbody tr")
            data = []
            row_count = await rows.count()
            
            for i in range(row_count):
                cells = rows.nth(i).locator("td")
                if await cells.count() >= 5:
                    low = self.clean_data(await cells.nth(1).inner_text())
                    if low == "-": continue
                    data.append({
                        "Low": low,
                        "High": self.clean_data(await cells.nth(2).inner_text()),
                        "Last": self.clean_data(await cells.nth(3).inner_text()),
                        "Weight Avg": self.clean_data(await cells.nth(4).inner_text())
                    })

            if data:
                pd.DataFrame(data).to_csv("market_data.csv", index=False)
                logger.info(f"✅ Success! Saved {len(data)} rows.")

            await browser.close()

if __name__ == "__main__":
    scraper = EpexScraper()
    asyncio.run(scraper.run())