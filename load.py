import sqlite3
from sqlalchemy import create_engine
import pandas as pd
import logging

class DataLoader:
    def __init__(self, db_path: str = "macroeconomic_warehouse.db"):
        self.db_path = db_path
        self.engine = create_engine(f"sqlite:///{db_path}")

    def initialize_warehouse(self, schema_file: str):
        """Executes the DDL schema file to prepare tables."""
        logging.info("Initializing Data Warehouse relational structures...")
        with open(schema_file, 'r') as f:
            schema_sql = f.read()
        
        with sqlite3.connect(self.db_path) as conn:
            conn.executescript(schema_sql)

    def load_warehouse(self, dim_countries, dim_indicators, dim_time, fact_macro_metrics):
        """Loads processed entities into target dimensional schema."""
        logging.info("Loading Dimension tables to database...")
        dim_countries.to_sql("dim_countries", con=self.engine, if_exists="replace", index=False)
        dim_indicators.to_sql("dim_indicators", con=self.engine, if_exists="replace", index=False)
        dim_time.to_sql("dim_time", con=self.engine, if_exists="replace", index=False)

        logging.info("Appending transactional metrics to Fact Table...")
        # Facts append dynamically over cycles
        fact_macro_metrics.to_sql("fact_macro_metrics", con=self.engine, if_exists="append", index=False)
        logging.info("Warehouse population complete.")