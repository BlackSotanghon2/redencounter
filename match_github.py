import requests
from github import Github, Auth
from dotenv import load_dotenv
import os
from match import match_score

# don't put naked tokens in the code
load_dotenv()
token = os.getenv("GITHUB_TOKEN")

def get_topics(username):
    headers = {
        "Authorization": f"Bearer {token}",
        "Accept": "application/vnd.github+json"
    }
    response = requests.get(
        f"https://api.github.com/users/{username}/starred",
        headers=headers
    )

    if response.status_code != 200:
        return []
    
    repos = response.json()
    topics = []
    for repo in repos:
        for topic in repo["topics"]:
            if topic not in topics:
                topics.append(topic)
    return topics

if __name__ == "__main__":
    my_topics = get_topics("BlackSotanghon2")
    their_topics = get_topics("gvanrossum")

    print(f"Their topics: {their_topics}")
    print(f"Number of their topics: {len(their_topics)}")

    score, shared = match_score(my_topics, their_topics)

    print(f"Your topics: {my_topics}")
    print(f"Shared topics: {shared}")
    print(f"Match score: {score}%")