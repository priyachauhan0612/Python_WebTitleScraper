import requests
from bs4 import BeautifulSoup

print("=== Website Title Scraper ===")

url = input("Enter Website URL: ")

try:
    response = requests.get(url)

    if response.status_code == 200:

        soup = BeautifulSoup(response.text, "html.parser")

        title = soup.title.string

        print("\nWebsite Title:")
        print(title)

        with open("website_titles.txt", "a") as file:
            file.write(f"{url} --> {title}\n")

        print("\nTitle saved successfully!")

    else:
        print("Unable to access website.")

except Exception as e:
    print("Error:", e)
    import requests
from bs4 import BeautifulSoup

print("=" * 40)
print("      WEBSITE TITLE SCRAPER")
print("=" * 40)

url = input("Enter Website URL: ")

try:
    response = requests.get(url, timeout=10)

    if response.status_code == 200:

        soup = BeautifulSoup(response.text, "html.parser")

        title = soup.title.string.strip()

        print("\nWebsite Title:")
        print(title)

        with open("website_titles.txt", "a") as file:
            file.write(f"{url} --> {title}\n")

        print("\nTitle saved successfully!")

    else:
        print(f"Failed to access website. Status Code: {response.status_code}")

except requests.exceptions.RequestException:
    print("Invalid URL or Network Error.")