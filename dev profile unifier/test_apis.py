import httpx
import os
from dotenv import load_dotenv

load_dotenv()

GITHUB_TOKEN = os.getenv("GITHUB_TOKEN")

# GitHub
response = httpx.get(
    "https://api.github.com/users/benhalpern",
    headers={"Authorization": f"token {GITHUB_TOKEN}"}
)
print("--- GITHUB ---")
print(response.json())

# Stack Overflow
so_response = httpx.get(
    "https://api.stackexchange.com/2.3/users?inname=ben+halpern&site=stackoverflow&key=" + os.getenv("STACKEXCHANGE_KEY")
)
print("\n--- STACK OVERFLOW ---")
print(so_response.json())

# Dev.to
devto_response = httpx.get("https://dev.to/api/users/by_username?url=ben")
print("\n--- DEV.TO ---")
print(devto_response.json())

# Hacker News
hn_response = httpx.get("https://hn.algolia.com/api/v1/search?tags=author_benhalpern")
print("\n--- HACKER NEWS ---")
print(hn_response.json())
