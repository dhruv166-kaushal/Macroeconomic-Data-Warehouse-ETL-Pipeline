import requests
import pandas as pd
import logging

logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')

class DataExtractor:
    def __init__(self):
        self.base_url = "https://api.worldbank.org/v2"
        self.indicators = {
            "NY.GDP.MKTP.CD": "GDP (Current USD)",
            "FP.CPI.TOTL.ZG": "Inflation (Annual %)",
            "SL.UEM.TOTL.ZS": "Unemployment (Total % of Labor Force)"
        }

    def fetch_indicator_data(self, indicator_code: str, country: str = "all", date_range: str = "2010:2025") -> pd.DataFrame:
        """Fetches historical macroeconomic data from World Bank API."""
        logging.info(f"Extracting indicator: {indicator_code} for period {date_range}")
        url = f"{self.base_url}/country/{country}/indicator/{indicator_code}"
        params = {"date": date_range, "format": "json", "per_page": 15000}
        
        try:
            response = requests.get(url, params=params)
            response.raise_for_status()
            data = response.json()
            
            if len(data) < 2 or not data[1]:
                logging.warning(f"No data returned for indicator {indicator_code}")
                return pd.DataFrame()
                
            records = []
            for item in data[1]:
                records.append({
                    "country_code": item["countryiso3code"],
                    "country_name": item["country"]["value"],
                    "indicator_code": item["indicator"]["id"],
                    "year": int(item["date"]),
                    "value": item["value"]
                })
            return pd.DataFrame(records)
        except Exception as e:
            logging.error(f"Failed to extract {indicator_code}: {str(e)}")
            return pd.DataFrame()