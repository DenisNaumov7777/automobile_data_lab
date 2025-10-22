# Automobile Data Analysis — Data Acquisition Lab

This project is part of a Data Analysis Lab exercise.  
The main objective is to **load, clean, and explore a dataset** using the Python `pandas` library.

---

## 🧩 Project Overview

A dataset is typically stored as a file (e.g., `.csv`, `.json`, `.xlsx`) and can reside on a local machine, a remote server, or cloud storage.  
To analyze data in Python — especially in a Jupyter Notebook — we first need to **load** it into our environment.

In this lab, we work with the **Automobile Dataset**, a CSV file from the UCI Machine Learning Repository.

---

## 🔗 Data Source

- **URL:** [UCI Machine Learning Repository – Automobile Data Set](https://archive.ics.uci.edu/ml/machine-learning-databases/autos/imports-85.data)  
- **Data Type:** CSV (Comma-Separated Values)
- **Alternative Mirror:**  
  [IBM Cloud Storage Copy](https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-DA0101EN-SkillsNetwork/labs/Data%20files/auto.csv)

---

## ⚙️ Technologies Used

- **Python 3**
- **Jupyter Notebook / Pyodide**
- **Libraries:**
  - `pandas`
  - `numpy`
  - `pyodide.http` (for fetching remote data)

---

## 🧠 Learning Objectives

1. Import and use the `pandas` library.  
2. Load a dataset from a remote URL.  
3. Assign proper column headers.  
4. Clean the dataset (replace missing values and drop incomplete rows).  
5. Save the cleaned data to a new `.csv` file.  
6. Display key information and descriptive statistics about the dataset.

---

## 🧩 Step-by-Step Summary

1️⃣ Import Required Libraries
```python
import pandas as pd
import numpy as np
from pyodide.http import pyfetch


2️⃣ Download the Dataset
async def download(url, filename):
    response = await pyfetch(url)
    if response.status == 200:
        with open(filename, "wb") as f:
            f.write(await response.bytes())


3️⃣ Load the Data into a DataFrame
file_path = "https://cf-courses-data.s3.us.cloud-object-storage.appdomain.cloud/IBMDeveloperSkillsNetwork-DA0101EN-SkillsNetwork/labs/Data%20files/auto.csv"
await download(file_path, "auto.csv")
df = pd.read_csv("auto.csv")


4️⃣ Add Column Headers
headers = ["symboling","normalized-losses","make","fuel-type","aspiration", 
           "num-of-doors","body-style","drive-wheels","engine-location",
           "wheel-base","length","width","height","curb-weight","engine-type",
           "num-of-cylinders","engine-size","fuel-system","bore","stroke",
           "compression-ratio","horsepower","peak-rpm","city-mpg","highway-mpg","price"]

df.columns = headers


5️⃣ Clean Missing Values
df = df.replace('?', np.NaN)
df = df.dropna(subset=["price"], axis=0)


6️⃣ Save Cleaned Dataset
df.to_csv("automobile.csv", index=False)


7️⃣ Explore Data
df.info()
df.describe(include="all")


📊 Example Output
Data Info

<class 'pandas.core.frame.DataFrame'>
Index: 200 entries, 0 to 203
Data columns (total 26 columns):
...
memory usage: 29.7+ KB


| make        | fuel-type | body-style  | engine-size | horsepower | price |
| ----------- | --------- | ----------- | ----------- | ---------- | ----- |
| alfa-romero | gas       | convertible | 130         | 111        | 13495 |
| audi        | gas       | sedan       | 109         | 102        | 13950 |


💾 Result

✅ The cleaned dataset was successfully saved as automobile.csv.
✅ Missing values in key columns were removed.
✅ Descriptive statistics and info summaries were generated.

📚 Author

Denis Naumov
Data Analysis Lab Project – IBM Skills Network / UCI Dataset
📅 October 2025