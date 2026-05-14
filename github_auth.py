# the token is generated from GitHub (github.com/settings/tokens)

from github import Github, Auth
from dotenv import load_dotenv
import os

load_dotenv()
token = os.getenv("GITHUB_TOKEN")

auth = Auth.Token(token)
g = Github(auth=auth)

user = g.get_user()
print("Logged in as:", user.login)
print("Name:", user.name)

headers = {
    "Authorization": f"Bearer {token}",
    "Accept": "application/vnd.github+json"
}

response = requests.get(
    "https://api.github.com/user/starred",
    headers=headers
)

repos = response.json()
print("Number of starred repos:", len(repos))

topics = []
for repo in repos:
    for topic in repo["topics"]:
        if topic not in topics:
            topics.append(topic)

print("Topics found:", topics)