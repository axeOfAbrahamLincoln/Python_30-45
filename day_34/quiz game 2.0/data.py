import requests

QUIZ_PARAMETERS = {
    "amount": 10,
    "type": "boolean",
}

response = requests.get("https://opentdb.com/api.php", params=QUIZ_PARAMETERS)
response.raise_for_status()
data = response.json()

question_data = data["results"]
