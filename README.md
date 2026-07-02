# Macroeconomic Data Warehouse ETL Pipeline

An automated data engineering pipeline designed to pull key macroeconomic indicators (GDP, Inflation, Unemployment) from open financial APIs, apply tabular analytical cleanses, and stage data inside a dynamic data warehouse schema for analytics.

## Data Warehouse Schema Layout
The analytical target utilizes a standard OLAP **Star Schema**:
* **Fact Table**: `fact_macro_metrics` (Quantitative observations of macro parameters)
* **Dimension Tables**: `dim_countries`, `dim_indicators`, `dim_time`

## Getting Started

### Prerequisites
* Python 3.10 or higher installed.

### Installation
1. Clone this pipeline repository:
   ```bash
   git clone [https://github.com/YOUR_USERNAME/Macroeconomic-Data-Warehouse-ETL-Pipeline.git](https://github.com/YOUR_USERNAME/Macroeconomic-Data-Warehouse-ETL-Pipeline.git)
   cd Macroeconomic-Data-Warehouse-ETL-Pipeline