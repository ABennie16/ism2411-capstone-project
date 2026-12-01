import pandas as pd

df = pd.read_csv("data/capstone_it_helpdesk.csv")   # _.csv has to match name of dataset
print(df.shape)
print(df.head())
df.info()
print(df.isnull().sum())
print(df.describe())

