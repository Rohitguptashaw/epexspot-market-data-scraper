from datetime import datetime, timedelta

def get_yesterday():
    return (datetime.now() - timedelta(days=1)).strftime("%Y-%m-%d")

CONFIG = {
    "base_url": "https://www.epexspot.com/en/market-results",
    "market_area": "GB",
    "delivery_date": get_yesterday(), # Dynamic!
    "modality": "Continuous",
    "product": "30",
    "data_mode": "table"
}