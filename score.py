import requests
import os
from dotenv import load_dotenv

load_dotenv()

API_KEY = os.getenv("IBM_API_KEY")
ENDPOINT = os.getenv("IBM_WATSONX_ENDPOINT")

token_response = requests.post(
    'https://iam.cloud.ibm.com/identity/token',
    data={"apikey": API_KEY, "grant_type": "urn:ibm:params:oauth:grant-type:apikey"},
    headers={"Content-Type": "application/x-www-form-urlencoded"}
)

if token_response.status_code == 200:
    mltoken = token_response.json().get("access_token")
    if not mltoken:
        raise Exception("Access token not found in response.")
else:
    raise Exception(f"Failed to retrieve access token. Status code: {token_response.status_code}\nResponse: {token_response.text}")

headers = {
    'Content-Type': 'application/json',
    'Authorization': f'Bearer {mltoken}'
}

payload = {
    "messages": [
        {
            "role": "user",
            "content": "What are the eligibility criteria for B.Tech?"
        }
    ]
}

response = requests.post(ENDPOINT, json=payload, headers=headers)

print("Scoring response:")
try:
    print(response.json())
except ValueError:
    print("Failed to parse JSON response.")
    print(response.text)
