#!/bin/bash

# Download the S&P 500 dataset
echo "Downloading data..."
curl -s "https://raw.githubusercontent.com/datasets/s-and-p-500-companies/refs/heads/main/data/constituents.csv" > data.csv

if [ ! -s data.csv ]; then
    echo "Error: Failed to download the file."
    exit 1
fi

echo ""
echo "Company Name | Location | Founding Year"
echo "-----------------------------------------"

# Parse the CSV, handling commas inside quotes using awk FPAT
tail -n +2 data.csv | awk -v FPAT='([^,]*)|("[^"]*")' '{
    name = $2
    loc = $5
    year = $8
    
    # Remove quotes from the location column
    gsub(/"/, "", loc)
    
    # Handle empty years so sorting works properly
    if (year == "") {
        year = 0
    }
    
    # Output format: Year|Name|Location (Year first for easy sorting)
    print year "|" name "|" loc
}' | sort -n | awk -F'|' '{
    year = $1
    name = $2
    loc = $3
    
    # Change back 0 to N/A for display
    if (year == "0") year = "N/A"
    
    print name " | " loc " | " year
}'

# Clean up
rm data.csv
