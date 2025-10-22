"""
==========================================================
 Automobile Data Analysis — Data Acquisition Lab
 Author: Denis Naumov
 Date: October 2025
==========================================================

This Python script demonstrates the process of loading,
cleaning, and analyzing the Automobile dataset from an
online CSV source using Pandas and NumPy.

Steps:
1. Import required libraries
2. Download dataset from remote URL
3. Load data into a Pandas DataFrame
4. Assign proper column headers
5. Handle missing values
6. Save cleaned dataset as 'automobile.csv'
7. Display summary and descriptive statistics
"""

# ==========================================================
# 1. Import required libraries
# ==========================================================
import pandas as pd
import numpy as np

# pyodide.http is used when running inside Pyodide (e.g., on Skills Network Labs)
# In local Python environment, you can skip the async download part
try:
    from pyodide.http import pyfetch
except ImportError:
    pyfetch = None


# ==========================================================
# 2. Define asynchronous download function
# ==========================================================
async def download(url, filename):
    """
    Download a file from a given URL using pyodide.http.pyfetch.
    Only needed if running in a browser or Pyodide environment.
    """
    if pyfetch is None:
        print("pyfetch not available — skipping download (use direct URL).")
        return

    response = await pyfetch(url)
    if response.status == 200:
        with open(filename, "wb") as f:
            f.write(await response.bytes())
        print(f"✅ File downloaded successfully: {filename}")
    else:
        print(f"❌ Failed to fetch file, status code: {response.status}")


# ==========================================================
# 3. Load dataset into a Pandas DataFrame
# ==========================================================
file_path = (
    "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/"
    "IBMDeveloperSkillsNetwork-DA0101EN-SkillsNetwork/labs/Data%20files/auto.csv"
)

# If running locally, you can comment out the async download line below
# await download(file_path, "auto.csv")
file_name = "auto.csv"

# Read CSV file into DataFrame
df = pd.read_csv(file_name)
print("✅ Dataset successfully loaded into DataFrame.\n")

# Preview the first 5 rows
print("First 5 rows of the dataset:")
print(df.head(5), "\n")

# Preview the last 10 rows
print("Last 10 rows of the dataset:")
print(df.tail(10), "\n")


# ==========================================================
# 4. Define and assign headers
# ==========================================================
headers = [
    "symboling", "normalized-losses", "make", "fuel-type", "aspiration",
    "num-of-doors", "body-style", "drive-wheels", "engine-location",
    "wheel-base", "length", "width", "height", "curb-weight", "engine-type",
    "num-of-cylinders", "engine-size", "fuel-system", "bore", "stroke",
    "compression-ratio", "horsepower", "peak-rpm", "city-mpg",
    "highway-mpg", "price"
]

df.columns = headers
print("✅ Column headers assigned successfully.\n")


# ==========================================================
# 5. Handle missing values
# ==========================================================
print("Replacing missing values ('?') with NaN...")
df = df.replace('?', np.NaN)

# Drop rows where price is missing
initial_shape = df.shape
df = df.dropna(subset=["price"], axis=0)
final_shape = df.shape
print(f"Rows before cleaning: {initial_shape[0]}, after cleaning: {final_shape[0]}\n")


# ==========================================================
# 6. Save the cleaned dataset
# ==========================================================
output_file = "automobile.csv"
df.to_csv(output_file, index=False)
print(f"💾 Cleaned dataset saved as '{output_file}'\n")


# ==========================================================
# 7. Explore dataset information
# ==========================================================
print("📊 DataFrame Info:")
df.info()
print("\n")

print("📈 Descriptive Statistics (Numerical Columns):")
print(df.describe(), "\n")

print("📋 Descriptive Statistics (All Columns):")
print(df.describe(include='all'), "\n")

print("✅ Lab completed successfully.")
