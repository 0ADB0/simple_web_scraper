import requests
from bs4 import BeautifulSoup
import lxml
import sys
import termcolor

target_url = "http://testphp.vulnweb.com"

def scrape_links(target_url):
    headers = {
        'User-Agent' : "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
    }

    try:
        res = requests.get(target_url,headers=headers,timeout=3)
        res.raise_for_status()
        soup = BeautifulSoup(res.content, 'lxml')
        all_links = soup.find_all('a')
        print(termcolor.colored(f"[+] Found {len(all_links)} links on {target_url}:\n",'green'))
        for link in all_links:
            print(f"{link.text.strip()}")
    except requests.exceptions.HTTPError as e:
        print(f"[ERROR] HTTP Error: {e}")
    except requests.exceptions.ConnectionError:
        print(f"[ERROR] Connection Error: Could not connect to {target_url}")
    except requests.exceptions.Timeout:
        print(f"[ERROR] Request timed out.")
    except requests.exceptions.RequestException as e:
        print(f"[ERROR] An unexpected error occurred: {e}")
    except ImportError:
        print("[ERROR] 'bs4' or 'lxml' not installed. Please run: pip install beautifulsoup4 lxml")
    
if __name__ == "__main__":
    try:
        from bs4 import BeautifulSoup
    except ImportError:
        print("[ERROR] 'BeautifulSoup4' library not found. Please install it: ")
        print("pip install beautifulsoup4")
        sys.exit(1)
    print("---Simple Web Scraper started---")
    scrape_links(target_url)
    print("---Scraping finished---")
