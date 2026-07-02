import logging
from src.extract import DataExtractor
from src.transform import DataTransformer
from src.load import DataLoader

def run_pipeline():
    logging.info("Starting Macroeconomic ETL Execution Cycle...")
    
    # 1. Extraction
    extractor = DataExtractor()
    raw_data = {}
    for indicator in extractor.indicators.keys():
        df = extractor.fetch_indicator_data(indicator, date_range="2015:2024")
        raw_data[indicator] = df

    # 2. Transformation
    transformer = DataTransformer()
    dim_countries, dim_indicators, dim_time, fact_macro = transformer.clean_and_shape(raw_data)

    # 3. Loading Phase
    loader = DataLoader(db_path="macroeconomic_warehouse.db")
    loader.initialize_warehouse(schema_file="sql/schema.sql")
    loader.load_warehouse(dim_countries, dim_indicators, dim_time, fact_macro)
    
    logging.info("ETL Execution Success.")

if __name__ == "__main__":
    run_pipeline()