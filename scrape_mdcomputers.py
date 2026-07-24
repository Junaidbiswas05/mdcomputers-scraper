import requests
from bs4 import BeautifulSoup
import csv
import sys
import urllib.parse

def scrape_mdcomputers(search_term):
    # Encode the search term for the URL (e.g. "external harddrive" becomes "external%20harddrive")
    encoded_term = urllib.parse.quote(search_term)
    url = f"https://mdcomputers.in/?route=product/search&search={encoded_term}"
    
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/91.0.4472.124 Safari/537.36"
    }
    
    try:
        res = requests.get(url, headers=headers)
        res.raise_for_status()
    except Exception as e:
        print("Error fetching the page:", e)
        return
        
    soup = BeautifulSoup(res.text, 'html.parser')
    products = []
    
    for item in soup.find_all('div', class_='product-item-container'):
        name_elem = item.find('h4')
        price_elem = item.find('span', class_='price-new')
        
        if name_elem and price_elem:
            title = name_elem.text.strip()
            price = price_elem.text.strip()
            products.append([title, price])
            
    if not products:
        print(f"No products found for search term: '{search_term}'.")
        return
        
    filename = f"md_products_{search_term.replace(' ', '_')}.csv"
    with open(filename, 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['Product Name', 'Price'])
        for p in products:
            writer.writerow(p)
            
    print(f"Scraping done. {len(products)} products saved to {filename}")

if __name__ == "__main__":
    # You can pass a search term via command line, otherwise it defaults to "external harddrive"
    term = sys.argv[1] if len(sys.argv) > 1 else "external harddrive"
    print(f"Searching MDComputers for: {term}...")
    scrape_mdcomputers(term)
