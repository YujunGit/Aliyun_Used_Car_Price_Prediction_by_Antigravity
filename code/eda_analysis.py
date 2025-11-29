import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
import seaborn as sns
import os

# Set display options to show all columns
pd.set_option('display.max_columns', None)
pd.set_option('display.width', 1000)

def load_data(path):
    print(f"Loading data from {path}...")
    return pd.read_csv(path, sep=' ')

def basic_info(df):
    print("\n--- First 5 rows ---")
    print(df.head())
    
    print("\n--- Data Info ---")
    print(df.info())
    
    print("\n--- Basic Statistics ---")
    print(df.describe())
    
    print("\n--- Missing Values ---")
    print(df.isnull().sum())

def main():
    data_path = '../data/used_car_train_20200313.csv'
    if not os.path.exists(data_path):
        print(f"File not found: {data_path}")
        return

    df = load_data(data_path)
    basic_info(df)

if __name__ == "__main__":
    main()
