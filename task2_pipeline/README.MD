# Weather Data Pipeline

## API Used
Open-Meteo API

Reason:
- Free to use
- No API key required
- Provides structured weather data

## Features
- Fetches weather data using API
- Handles API errors
- Uses logging
- Transforms JSON into tabular format
- Adds derived field: hot_weather
- Saves transformed data to CSV
- Loads data into BigQuery
- Runs SQL query for analysis

## Technologies Used
- Python
- requests
- pandas
- Google BigQuery

## How to Run

Install dependencies:

pip install -r requirements.txt

Run script:

python main.py

## BigQuery Setup
1. Created dataset: weather_dataset
2. Created table: weather_table
3. Uploaded weather_data.csv
4. Used auto-detect schema

## SQL Query

SELECT
  AVG(temperature) AS average_temperature,
  MAX(windspeed) AS highest_windspeed
FROM `gen-lang-client-0662494027.weather_dataset.weather_table`;

## Production Thoughts

### Scheduling
Use cron jobs or Apache Airflow.

### Failure Monitoring
Use logging and email alerts.

### Scaling
- Batch processing
- Partitioned tables
- Cloud storage integration