import requests

# headers are cover letters when requesting info from a website?
headers = {"User-Agent": "redencounter/0.1 by BlackSotanghon"}

response = requests.get("https://www.reddit.com/r/python/about.json", headers=headers)
print(response.status_code)

data = response.json()
print(data["data"]["display_name"])
print(data["data"]["subscribers"])

# json is raw data that python can read directly
# import json
# print(json.dumps(data, indent=2))