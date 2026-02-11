import requests
import json

url = "https://api.chucknorris.io/jokes/random"

jokes = []

for _ in range(20):  # количество шуток
    response = requests.get(url)
    data = response.json()
    jokes.append(data["value"])

with open("chuck_jokes.json", "w", encoding="utf-8") as f:
    json.dump(jokes, f, ensure_ascii=False, indent=2)

print("Chuck Norris jokes have been saved")
