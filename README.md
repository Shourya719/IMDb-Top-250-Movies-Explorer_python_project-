# IMDb Top 250 Movies Explorer

## About the Project

IMDb Top 250 Movies Explorer is a data analysis project focused on exploring the IMDb Top 250 Movies dataset using Python and its libraries.

The project involves data inspection, cleaning, exploratory data analysis (EDA), statistical analysis and visualization to identify patterns in movie genres, release years, ratings and runtimes.

## Objectives

- Understand and inspect a real-world movie dataset.
- Identify and handle missing and inconsistent data.
- Perform exploratory data analysis.
- Explore distributions and statistical patterns.
- Identify potential outliers.
- Communicate findings through visualizations and documentation.

## Technologies and Libraries

- Python
- NumPy
- Pandas
- Matplotlib
- Seaborn

## Dataset

The dataset contains 250 movies and 13 original columns, including:

- Movie name
- Release year
- IMDb rating
- Genre
- Certificate
- Runtime
- Budget
- Box office
- Cast
- Directors
- Writers

A cleaned dataset was also created during the project, including a numerical runtime column (`runtime_minutes`).

## Project Structure

```
IMDb Top 250 Movies Explorer/
│
├── data/
│   ├── IMDB Top 250 Movies.csv
│   └── IMDB 250 Movies Cleaned.csv
│
├── visualization/
│   ├── Top 10 genres visualization
│   ├── Rating distribution histogram
│   ├── Rating box plot
│   ├── Runtime distribution histogram
│   └── Runtime box plot
│
├── main.py
├── dataset_analysis.md
├── README.md
└── .gitignore
```

## Analysis Performed

### 1. Genre Analysis
Explored genre frequencies and identified the most frequently represented genres using categorical analysis and visualizations.

### 2. Release-Year and Decade Analysis
Examined the distribution of movies across release years and decades to identify periods with higher representation.

### 3. Rating Analysis
Analysed IMDb rating distributions using descriptive statistics, histograms, box plots and outlier detection.

### 4. Runtime Analysis
Converted movie runtimes into minutes and examined runtime distributions, categories, skewness and potential outliers using the IQR method.

## Key Findings

- 250 movies were analysed.
- 55.2% of movies were released in 1990 or later.
- The 2000s had the highest representation, with 48 movies.
- The median IMDb rating was 8.2.
- 97.2% of movies had ratings between 8.0 and 8.9.
- The average runtime was approximately 129 minutes.
- 59.2% of movies had runtimes exceeding 120 minutes.

## What I Learned

Through this project, I gained practical experience in:

- Data inspection and cleaning using Pandas.
- Handling missing and inconsistent values.
- String manipulation and regular expressions.
- Descriptive statistics and exploratory data analysis.
- Working with categorical and numerical data.
- Data visualization using Matplotlib.
- Identifying and interpreting potential statistical outliers.
- Documenting and managing a Python project using Git and GitHub.

## Limitations

- The dataset represents only IMDb's Top 250 Movies.
- Genre categories are not mutually exclusive.
- Some financial information was unavailable.
- The findings should not be generalized to the entire movie industry.

## Project Status

Completed — Initial Data Analysis Project.