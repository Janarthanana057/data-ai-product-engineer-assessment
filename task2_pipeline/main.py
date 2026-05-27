import requests

url = "https://api.open-meteo.com/v1/forecast?latitude=13.08&longitude=80.27&current_weather=true"

response = requests.get(url)

data = response.json()

print(data)