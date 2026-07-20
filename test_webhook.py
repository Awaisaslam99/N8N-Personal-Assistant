import requests


user_message = "Can you tell me about black holes in 3-4 lines"

request_message = {"message": user_message}

url = "http://localhost:5678/webhook-test/ee73e6b0-5f3f-46b9-86db-af2a44c12017"

response = requests.post(url, json=request_message)

print(response.status_code)

data = response.json()


print(data[0]['output'])