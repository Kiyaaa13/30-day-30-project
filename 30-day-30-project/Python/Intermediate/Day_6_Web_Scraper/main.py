# Day 6: Web Scraper - main.py

import requests
from bs4 import BeautifulSoup

def scrape_quotes():
    """Scrape quotes from quotes.toscrape.com"""
    
    url = "http://quotes.toscrape.com/"
    
    try:
        # Fetch HTML
        response = requests.get(url, timeout=5)
        response.raise_for_status()
        
        # Parse HTML
        soup = BeautifulSoup(response.content, 'html.parser')
        
        # Find all quote divs
        quotes = soup.find_all('div', class_='quote')
        
        print("=" * 60)
        print("          📚 QUOTES FROM THE INTERNET 📚")
        print("=" * 60)
        
        for i, quote in enumerate(quotes, 1):
            # Extract text and author
            text = quote.find('span', class_='text').get_text()
            author = quote.find('small', class_='author').get_text()
            
            print(f"\n{i}. {text}")
            print(f"   — {author}")
        
        print("\n" + "=" * 60)
        print(f"\n✅ Successfully scraped {len(quotes)} quotes!")
        
    except requests.exceptions.Timeout:
        print("❌ Request timeout - server took too long")
    except requests.exceptions.ConnectionError:
        print("❌ Connection error - check internet")
    except requests.exceptions.HTTPError as e:
        print(f"❌ HTTP error: {e.response.status_code}")
    except Exception as e:
        print(f"❌ Error: {e}")


if __name__ == "__main__":
    scrape_quotes()
