import requests
from bs4 import BeautifulSoup

try:
    # Website URL
    url = "https://telanganatoday.com/"

    # Send request to the website
    response = requests.get(url)

    # Check if request was successful
    if response.status_code == 200:
        soup = BeautifulSoup(response.text, "html.parser")

        # Find all headline tags
        headlines = soup.find_all("h2")

        print("\n📰 Latest News Headlines:\n")

        count = 1
        for headline in headlines[:10]:  # Display first 10 headlines
            text = headline.get_text().strip()
            if text:
                print(f"{count}. {text}")
                count += 1

    else:
        print("❌ Failed to retrieve the webpage.")

except requests.exceptions.RequestException as e:
    print("❌ Network error occurred:", e)

except Exception as e:
    print("❌ An unexpected error occurred:", e)
