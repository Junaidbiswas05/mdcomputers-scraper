# MDComputers Scraper & Data Processor

This repository contains two scripts built as part of an assessment.

## 1. Python Web Scraper (`scrape_mdcomputers.py`)

A Python script to scrape product names and prices from MDComputers.

### Requirements:
- Python 3.x
- `requests`
- `beautifulsoup4`

You can install the dependencies via:
```bash
pip install requests beautifulsoup4
```

### How to run:
```bash
python scrape_mdcomputers.py
```
This will fetch the products and save them into a `md_products.csv` file.

## 2. Shell Data Processor (`company_details.sh`)

A Bash script that downloads S&P 500 company data from a CSV, extracts specific columns (Company Name, Location, Founding Year), and sorts them by the founding year.

### Requirements:
- A Unix-like environment (Linux, macOS, or Git Bash on Windows)
- `curl`, `awk`, `sort`

### How to run:
First, give execution permissions to the script:
```bash
chmod +x company_details.sh
```

Then run it:
```bash
./company_details.sh
```
