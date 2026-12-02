"""
Download the ENIGH 2024 microdata into data/raw/ using mxcensus.
Run with: python data/get_data.py
"""
import mxcensus
import pandas as pd
from pathlib import Path

# Define paths
RAW_PATH = Path(__file__).parent / "raw"
RAW_PATH.mkdir(parents=True, exist_ok=True)

print("Downloading ENIGH 2024 household data via mxcensus...")
# This will fetch the data and return a clean, labelled DataFrame
# (The first time you run it, it might take a couple of minutes to download)
df_hogares = mxcensus.load_enigh_hogares(period="2024")

# Save it as CSV in data/raw/ so your 01_load.py can read it
output_file = RAW_PATH / "concentradohogar.csv"
df_hogares.to_csv(output_file, index=False)

print(f"Data successfully downloaded and saved to {output_file}")