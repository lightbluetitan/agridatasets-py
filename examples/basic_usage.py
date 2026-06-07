"""
Basic usage example for agridatasets

Run:
    python basic_usage.py
"""

import agridatasets as agd

print("=== agridatasets: Basic Usage Example ===\n")

# Load a dataset
print("Loading 'bamboo_growth' dataset...")
bamboo_001 = agd.load_dataset("bamboo_growth")

# Show basic information
print("\nFirst 5 rows:")
print(bamboo_001.head())

print("\nDataset shape:")
print(bamboo_001.shape)

print("\nColumn names:")
print(list(bamboo_001.columns))

# Load another dataset
print("\nLoading 'cows_insemination' dataset...")
cows_insemination_001 = agd.load_dataset("cows_insemination")

print("\nFirst 5 rows:")
print(cows_insemination_001.head())

# List all available datasets
print("Available datasets:")
print(agd.list_datasets())

# Describe a dataset
print("\nDataset description:")
print(agd.describe("cows_insemination"))

print("\nDone.")