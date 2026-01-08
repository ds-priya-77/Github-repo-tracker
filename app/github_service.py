import requests
from urllib.parse import urlparse


def fetch_repo_details(repo_url):
    parsed = urlparse(str(repo_url))

    if parsed.netloc != "github.com":
        raise ValueError("Not a GitHub URL")

    path_parts = parsed.path.strip("/").split("/")
    if len(path_parts) != 2:
        raise ValueError("Invalid GitHub repository path")

    owner, repo = path_parts

    api_url = f"https://api.github.com/repos/{owner}/{repo}"

    response = requests.get(
        api_url,
        headers={"Accept": "application/vnd.github+json"},
        timeout=10,
    )

    if response.status_code == 404:
        raise ValueError("Repository not found")

    if response.status_code != 200:
        raise ValueError("GitHub API error")

    data = response.json()

    return {
        "repo_name": data["name"],
        "owner": data["owner"]["login"],
        "stars": data["stargazers_count"],
        "description": data.get("description"),
    }

