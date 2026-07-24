import requests
from bs4 import BeautifulSoup
import csv

def main():
    url = "https://mdcomputers.in/processor"
    
    headers = {
        "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64)"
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
        print("No products found. HTML structure might have changed.")
        return
        
    with open('md_products.csv', 'w', newline='', encoding='utf-8') as f:
        writer = csv.writer(f)
        writer.writerow(['Product Name', 'Price'])
        for p in products:
            writer.writerow(p)
            
    print(f"Scraping done. {len(products)} products saved to md_products.csv")

if __name__ == "__main__":
    main()
