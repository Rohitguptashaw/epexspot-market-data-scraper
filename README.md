# epexspot-market-data-scraper

A robust, automated web-scraping tool designed to extract energy market data from the EPEX SPOT platform. This project utilizes [Playwright](https://playwright.dev/) for browser automation, [Pandas](https://pandas.pydata.org/) for data processing, and [Pytest](https://pytest.org/) for quality assurance.

## Features
- **Dynamic Scraping**: Automatically fetches market data for the previous day.
- **Resilient Automation**: Handles CAPTCHAs, cookie banners, and dynamic page loading with manual intervention support.
- **Data Integrity**: Automatically cleans formatting to ensure a clean, machine-readable CSV output.
- **Automated Testing**: Includes a test suite to verify data schema and integrity.

## Installation

1. **Clone the repository**:
   ```bash
   git clone [https://github.com/Rohitguptashaw/epexspot-market-data-scraper.git](https://github.com/Rohitguptashaw/epexspot-market-data-scraper.git)
   cd epexspot-market-data-scraper

2. Install dependencies:

    pip install -r requirements.txt
    playwright install

    **Usage**
    Run the Scraper
    To fetch market data and generate market_data.csv:

    Bash
    python scraper.py
    Run the Tests
    To ensure the scraper is functioning correctly and the data structure is valid:

    **Bash**
    pytest test_scraper.py


    **Project Structure**
    scraper.py: Main execution script containing browser automation and scraping logic.

    config.py: Centralized configuration for URLs and market parameters.

    test_scraper.py: Pytest suite for verifying data format and field existence.

    requirements.txt: Project dependencies.

    .gitignore: Specifies files to be ignored by Git (e.g., user_data/, market_data.csv).

    **Technical Notes**
    Browser Automation: Uses Playwright in non-headless mode to allow for manual CAPTCHA solving when necessary.

    Error Handling: Implements retry loops and visibility wait-times to accommodate dynamic web elements.

    **Created by Rohit Kumar Gupta**