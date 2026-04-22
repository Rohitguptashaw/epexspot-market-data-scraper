import pytest
from scraper import MarketScraper
from config import CONFIG

@pytest.mark.asyncio
async def test_scraper_data_integrity():
    scraper = MarketScraper(CONFIG)
    data = await scraper.fetch_data()

    # 1. Basic sanity checks
    assert data is not None, "Scraper returned None"
    assert isinstance(data, list), "Data should be a list"
    assert len(data) > 0, "No rows were scraped"

    # 2. Schema validation
    # Check that the first row contains all expected keys
    expected_keys = {"Low", "High", "Last", "Weight Avg"}
    assert expected_keys.issubset(data[0].keys()), f"Missing keys in data. Got: {data[0].keys()}"

    # 3. Data type validation
    # Ensure values are not empty strings or dashes (as we discussed previously)
    for row in data:
        for key in expected_keys:
            val = row[key]
            assert val != "-", f"Found '-' in {key} for row {row}"
            # Ensure it can be cast to float (validating numeric data)
            try:
                float(val)
            except ValueError:
                pytest.fail(f"Value '{val}' in {key} is not a valid number")