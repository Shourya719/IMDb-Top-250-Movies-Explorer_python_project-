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


"""Data cleaning"""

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
clean_df.loc[76, "run_time"] = "2h 29m"
runtime_parts=clean_df["run_time"].str.extract(r"(?:(\d+)h)?\s*(?:(\d+)m)?")
runtime_minutes=(runtime_parts[0].fillna("0").astype("Int64"))*60+(runtime_parts[1].fillna("0").astype("Int64"))
clean_df.insert(6,"runtime_minutes",runtime_minutes)

print(clean_df[["budget","box_office","runtime_minutes"]].to_string())
print(clean_df[["budget","box_office","runtime_minutes"]].info())

clean_df.to_csv("data/IMDB 250 Movies Cleaned.csv",index=False)


"""Data visualization of genres"""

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


"""Data analysis with release year"""

print(clean_df["year"].describe())
print(clean_df["year"].value_counts().to_string())
clean_df["decade"]=(clean_df["year"]//10)*10
decade_count=clean_df["decade"].value_counts()
print(decade_count)
decade_dict=pd.DataFrame(list(decade_count.items()),columns=["decade","frequency"])
print(decade_dict)

#brute force method
list=[]
for i in range(len(decade_dict)):
    if decade_dict.iloc[i,0]>=1990:
        list.append(decade_dict.iloc[i,1])
print((sum(list)/250)*100)
print(100-(sum(list)/250)*100)

#better way
count1=decade_dict.loc[decade_dict["decade"]>=1990,"frequency"].sum()
count2=decade_dict.loc[decade_dict["decade"]<1990,"frequency"].sum()
perc1=count1/250*100
perc2=count2/250*100
print(perc1,perc2)

#optimal way
count1=(clean_df["year"]>=1990).sum()
count2=(clean_df["year"]<1990).sum()
perc1=count1/250*100
perc2=count2/250*100
print(perc1,perc2)

"""Data analysis on rating"""
print(clean_df["rating"].describe())
print(clean_df["rating"].info())
print(clean_df["rating"].head())
print(clean_df["rating"].sum())
print(clean_df["rating"].count())

plt.hist(clean_df["rating"],color="black",edgecolor="white",bins=15)
plt.xlabel("IMDB rating")
plt.ylabel("count")
plt.title("Distribution of IMDB rating(250 movies, 1921 - 2022)")
plt.axvline(clean_df["rating"].mean(),color="grey",label="mean",linestyle="dashed")
plt.axvline(clean_df["rating"].median(),color="green",label="median",linestyle="dashed")
plt.axvline(clean_df["rating"].quantile(0.25),color="red",label="Q1",linestyle="dashed")
plt.axvline(clean_df["rating"].quantile(0.75),color="red",label="Q3",linestyle="dashed")
plt.legend()
plt.savefig("visualization/Distribution of IMDB rating(250 movies, 1921 - 2022).png")
plt.show()
count1=(clean_df["rating"]>=9.0).sum()
print(count1)
count2=(clean_df["rating"]<8.0).sum()
print(count2)
count3=((clean_df["rating"]>=8.0) & (clean_df["rating"]<=8.9)).sum()
print(count3)
percentage=(count3/250)*100
print(percentage)
print(clean_df["rating"].quantile([0.25,0.5,0.75]))
print(clean_df["rating"].quantile(0.75)-clean_df["rating"].quantile(0.25))
print(clean_df["rating"].skew())
plt.boxplot(clean_df["rating"],orientation="horizontal")
plt.title("Boxplot of ratings")
plt.savefig("visualization/Distribution of rating in box plot.png")
plt.show()


"""Data analysis on run time"""
print(clean_df["run_time"].describe())
print(clean_df["runtime_minutes"].describe())
plt.hist(clean_df["runtime_minutes"],bins=20,color="green",edgecolor="black")
plt.xlabel("runtime")
plt.ylabel("frequency")
plt.title("Distribution of runtime")
plt.savefig("visualization/Distribution of runtime")
plt.show()
plt.boxplot(clean_df["runtime_minutes"],orientation="horizontal")
plt.title("Box plot of runtime")
plt.savefig("visualization/box plot of runtime")
plt.show()
print((clean_df["runtime_minutes"]<=120).sum())
print(((clean_df["runtime_minutes"]>120) & (clean_df["runtime_minutes"]<180)).sum())
print((clean_df["runtime_minutes"]>=180).sum())
print((((clean_df["runtime_minutes"]>120).sum())/250)*100)
print(clean_df["runtime_minutes"].skew())
q1=(clean_df["runtime_minutes"].quantile(0.25))
q3=(clean_df["runtime_minutes"].quantile(0.75))
iQR=q3-q1
lower_bound=q1-1.5*(iQR)
upper_bound=q3+1.5*(iQR)
print(((clean_df["runtime_minutes"]<lower_bound) | (clean_df["runtime_minutes"]>upper_bound)).sum())
print(clean_df[(clean_df["runtime_minutes"]<lower_bound) | (clean_df["runtime_minutes"]>upper_bound)][["name","run_time"]])