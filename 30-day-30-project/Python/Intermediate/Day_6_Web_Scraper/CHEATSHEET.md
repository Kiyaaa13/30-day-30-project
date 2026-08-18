# Day 6: Web Scraper - Code + Cheatsheet

## 📝 Code (main.py)

```python
import requests
from bs4 import BeautifulSoup

def scrape_quotes():
    """Scrape quotes from quotes.toscrape.com"""
    
    url = "http://quotes.toscrape.com/"
    
    try:
        # Fetch HTML
        response = requests.get(url)
        response.raise_for_status()  # Raise exception if status code is error
        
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
        
    except requests.exceptions.RequestException as e:
        print(f"❌ Error fetching page: {e}")
    except Exception as e:
        print(f"❌ Error parsing HTML: {e}")


if __name__ == "__main__":
    scrape_quotes()
```

---

## 🎯 Key Concepts (Quick Ref)

| Concept | Purpose | Example |
|---------|---------|---------|
| `requests` | HTTP requests | `requests.get(url)` |
| `BeautifulSoup` | Parse HTML | `BeautifulSoup(html, 'html.parser')` |
| `.find()` | Find first element | `soup.find('div', class_='class')` |
| `.find_all()` | Find all elements | `soup.find_all('span')` |
| `.get_text()` | Extract text | `element.get_text()` |
| `.select()` | CSS selector | `soup.select('.class')` |

---

## 🛠️ Setup

```bash
# Install required libraries
pip install requests beautifulsoup4
```

---

## ⚠️ Web Scraping Ethics

- ✅ Check `robots.txt`
- ✅ Use delays between requests
- ✅ Respect Terms of Service
- ❌ Don't overload servers
- ❌ Don't scrape personal data

---

## 💡 Video Script (30 sec)

1. "Hari 6: Web Scraper! Ambil data dari internet! 🌐" (2s)
2. [Demo: fetch quotes page] (5s)
3. "requests library + BeautifulSoup untuk parse HTML" (15s)
4. [Show formatted output] (8s)

---

## 📌 Common Selectors

```python
soup.find('div')                    # First div
soup.find_all('p')                  # All p tags
soup.find('div', class_='header')   # By class
soup.find('p', id='intro')          # By id
soup.select('.class')               # CSS selector
soup.select('#id')                  # ID selector
```
