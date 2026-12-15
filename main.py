import numpy as np
import pandas as pd
import matplotlib.pyplot as plt
import seaborn as sns
df=pd.read_csv("data/IMDB Top 250 Movies.csv")
clean_df=df.copy()

print(df.info())
print(df.describe())
print(df.head(2))
print(df.duplicated())
print(df.isnull())
print(df.duplicated().sum())
print(df.isnull().sum())

print(df["budget"].unique())
print(df["box_office"].unique())
print(df["run_time"].unique()[0:20])

print(df["budget"].str.contains("$",regex=False).sum())
print(df["budget"].str.contains("Not Available",regex=False).sum())
print(df["box_office"].str.contains("$",regex=False).sum())
clean_df["budget"]=clean_df["budget"].str.replace("$","",regex=False)
clean_df["budget"]=clean_df["budget"].str.replace("RF","",regex=False)
clean_df["budget"]=clean_df["budget"].str.replace("EM","",regex=False)
clean_df["budget"]=clean_df["budget"].replace("Not Available",np.nan,regex=True)

print(df["box_office"].str.contains("Not Available",regex=False).sum())
print(df["box_office"].str.contains("(estimated)",regex=False).sum())
clean_df["box_office"]=clean_df["box_office"].str.replace("Not Available","",regex=False)
clean_df["box_office"]=clean_df["box_office"].str.replace("(estimated)","",regex=False)
print(clean_df[["budget","box_office"]].to_string())

clean_df["box_office"]=pd.to_numeric(clean_df["box_office"],errors="coerce")
clean_df["budget"]=pd.to_numeric(clean_df["budget"],errors="coerce")
print(clean_df[["budget","box_office"]].to_string())

print(clean_df[["budget","box_office"]].info())
print(clean_df[["budget","box_office"]].isnull().sum())

clean_df["run_time"]=clean_df["run_time"].replace("Not Available",np.nan,regex=False)
runtime_parts=clean_df["run_time"].str.extract(r"(\d+)h\s*(\d+)m")
runtime_minutes=(runtime_parts[0].astype("Int64"))*60+(runtime_parts[1].astype("Int64"))
clean_df=clean_df.drop(labels="run_time",axis=1)
clean_df.insert(6,"runtime_minutes",runtime_minutes)

print(clean_df[["budget","box_office","runtime_minutes"]].to_string())
print(clean_df[["budget","box_office","runtime_minutes"]].info())

clean_df.to_csv("data/IMDB 250 Movies Cleaned.csv",index=False)