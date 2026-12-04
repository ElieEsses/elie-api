import os
import subprocess

import requests
from dotenv import load_dotenv

load_dotenv()

EMAIL = os.getenv("TOKEN_USER")
PASSWORD = os.getenv("TOKEN_PASSWORD")

response = requests.post(
    "http://localhost:8000/auth/login",
    json={
        "email": EMAIL,
        "password": PASSWORD,
    },
    timeout=15,
)

if not response.ok:
    print("Status:", response.status_code)
    print("Error:", response.json())

response.raise_for_status()

access_token = response.cookies["access_token"]

subprocess.run(
    ["pbcopy"],
    input=access_token,
    text=True,
    check=True,
)

print("Access token copied to clipboard.")
