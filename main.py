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

#pandas way
genres=clean_df["genre"].str.split(",").apply(lambda x: [genre.strip() for genre in x])
all_genres=genres.explode()
print(all_genres.shape)

#python conventional way
combine=[]
for i in genres:
    combine+=i
print(len(combine))
print(combine)

genre_counts={}
for genre in combine:
    if genre in genre_counts:
        genre_counts[genre]+=1
    else:
        genre_counts[genre]=1
top_genres=pd.DataFrame(list(genre_counts.items()),columns=["genre","freq"])
top_genres=top_genres.sort_values(by="freq",ascending=False)
print(top_genres.head())

plt.figure(figsize=(13,6))
plt.subplot(1,2,1)
plt.barh(top_genres["genre"].head(10),top_genres["freq"].head(10))
plt.xlabel("genre")
plt.ylabel("freq")
plt.title("horizontal bar graph")
plt.subplot(1,2,2)
plt.pie(x=top_genres["freq"].head(10),labels=top_genres["genre"].head(10),autopct="%1.2f%%")
plt.title("pie graph")
plt.suptitle("visualization of top 10 genres")
plt.savefig("visualization/top_10_genres.png",dpi=300,bbox_inches="tight")
plt.show()
