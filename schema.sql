-- Dimension Table: Countries
CREATE TABLE IF NOT EXISTS dim_countries (
    country_code VARCHAR(3) PRIMARY KEY,
    country_name VARCHAR(100),
    region VARCHAR(100),
    income_level VARCHAR(50)
);

-- Dimension Table: Indicators
CREATE TABLE IF NOT EXISTS dim_indicators (
    indicator_code VARCHAR(50) PRIMARY KEY,
    indicator_name VARCHAR(150),
    category VARCHAR(50)
);

-- Dimension Table: Time
CREATE TABLE IF NOT EXISTS dim_time (
    year INT PRIMARY KEY
);

-- Fact Table: Macroeconomic Metrics
CREATE TABLE IF NOT EXISTS fact_macro_metrics (
    fact_id INTEGER PRIMARY KEY AUTOINCREMENT,
    country_code VARCHAR(3),
    indicator_code VARCHAR(50),
    year INT,
    value REAL,
    FOREIGN KEY (country_code) REFERENCES dim_countries(country_code),
    FOREIGN KEY (indicator_code) REFERENCES dim_indicators(indicator_code),
    FOREIGN KEY (year) REFERENCES dim_time(year)
);