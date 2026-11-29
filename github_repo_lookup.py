import requests
repo_name = input("Enter the GitHub repository (e.g., pallets/flask): ").strip()
url = f"https://api.github.com/repos/{repo_name}"

try:
    response = requests.get(url, timeout=10)
    response.raise_for_status()
    
    repo = response.json()
    print(f"Repository: {repo['full_name']}")
    print(f"Language: {repo['language']}")
    print(f"Stars: {repo['stargazers_count']}")

except requests.exceptions.HTTPError:
    if response.status_code == 404:
        print("Repository not found. Please check the owner and repository name.")
    else:
        print(f"GitHub returned an HTTP error: {response.status_code}")
except requests.exceptions.Timeout:
    print("The request timed out. Please try again.")
except requests.exceptions.RequestException as error:
    print(f"Request failed: {error}")