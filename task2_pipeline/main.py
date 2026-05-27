import requests
import logging
import pandas as pd

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

url = "https://api.open-meteo.com/v1/forecast?latitude=13.08&longitude=80.27&current_weather=true"

try:
    logging.info("Fetching weather data from API...")

    response = requests.get(url)

    response.raise_for_status()

    data = response.json()

    logging.info("API data fetched successfully")

    current = data["current_weather"]

    weather_data = {
        "temperature": [current["temperature"]],
        "windspeed": [current["windspeed"]],
        "winddirection": [current["winddirection"]],
        "weathercode": [current["weathercode"]],
        "is_day": [current["is_day"]],
        "time": [current["time"]]
    }

    df = pd.DataFrame(weather_data)

    df["hot_weather"] = df["temperature"] > 35

    print(df)

    df.to_csv("weather_data.csv", index=False)

    logging.info("Data saved successfully")

except requests.exceptions.RequestException as e:
    logging.error(f"API request failed: {e}")

except Exception as e:
    logging.error(f"Unexpected error: {e}")