import pandas as pd
import logging

class DataTransformer:
    @staticmethod
    def clean_and_shape(df_dict: dict) -> tuple[pd.DataFrame, pd.DataFrame, pd.DataFrame, pd.DataFrame]:
        """Cleans, handles missing data, and creates Dimension and Fact tables."""
        logging.info("Starting transformation phase...")
        
        # Combine dataframes from extraction
        combined_df = pd.concat([df for df in df_dict.values() if not df.empty], ignore_index=True)
        
        if combined_df.empty:
            raise ValueError("No data available for transformation.")

        # Drop rows missing essential keys or values
        combined_df = combined_df.dropna(subset=["country_code", "year", "value"])
        combined_df = combined_df[combined_df["country_code"] != ""]

        # 1. dim_countries
        dim_countries = combined_df[["country_code", "country_name"]].drop_duplicates().reset_index(drop=True)
        # Placeholder extensions for regional columns typically expected in star schema
        dim_countries["region"] = "Unknown"
        dim_countries["income_level"] = "Unknown"

        # 2. dim_indicators
        indicator_mapping = {
            "NY.GDP.MKTP.CD": ("GDP (Current USD)", "Economic Activity"),
            "FP.CPI.TOTL.ZG": ("Inflation (Annual %)", "Prices"),
            "SL.UEM.TOTL.ZS": ("Unemployment (Total %)", "Labor Market")
        }
        dim_indicators = pd.DataFrame([
            {"indicator_code": code, "indicator_name": meta[0], "category": meta[1]}
            for code, meta in indicator_mapping.items()
        ])

        # 3. dim_time
        dim_time = pd.DataFrame({"year": combined_df["year"].unique()}).sort_values("year").reset_index(drop=True)

        # 4. fact_macro_metrics
        fact_macro_metrics = combined_df[["country_code", "indicator_code", "year", "value"]].copy()

        logging.info(f"Transformation complete. Generated {len(fact_macro_metrics)} fact rows.")
        return dim_countries, dim_indicators, dim_time, fact_macro_metrics