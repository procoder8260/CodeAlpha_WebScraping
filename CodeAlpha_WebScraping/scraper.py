import requests
from bs4 import BeautifulSoup
import pandas as pd

# Target URL
url = "http://quotes.toscrape.com/"

response = requests.get(url)
soup = BeautifulSoup(response.text, "html.parser")

quotes_data = []

quotes = soup.find_all("div", class_="quote")

for quote in quotes:
    text = quote.find("span", class_="text").text
    author = quote.find("small", class_="author").text
    tags = [tag.text for tag in quote.find_all("a", class_="tag")]
    
    quotes_data.append({
        "Quote": text,
        "Author": author,
        "Tags": ", ".join(tags)
    })

# Convert to DataFrame
df = pd.DataFrame(quotes_data)

# Save to CSV
df.to_csv("quotes_dataset.csv", index=False)

print("✅ Dataset Created Successfully!")
print(df.head())