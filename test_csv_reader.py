"""
Test script for the CSV extraction module.
"""

from src.extraction.csv_reader import read_csv_file, get_csv_info

# Specify the CSV file location
file_path = "data/sample_customers.csv"

# Extract CSV data
data = read_csv_file(file_path)

# Generate extraction information
csv_info = get_csv_info(data)

# Display extracted data
print("\nExtracted Data:")
print(data)

# Display extraction information
print("\nExtraction Information:")
print(csv_info)