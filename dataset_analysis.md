# IMDb Top 250 Movies Explorer

## Dataset Overview
- Total records: 250
- Total columns: 13
- Each row represents one movie.
- Duplicate rows: 0
- Missing values: 0

## Column Classification

| Category | Columns |
|---|---|
| Numerical | rank, year, rating |
| Text/Categorical | name, genre, certificate, tagline, casts, directors, writers |
| Stored as text but potentially convertible | budget, box_office, run_time |

## Initial Findings
- Budget and box_office are stored as strings.
- Runtime is stored as a string.
- Financial columns need inspection before conversion.
- Runtime should be converted into a numerical duration, preferably minutes.

## Data Cleaning
- Created a separate cleaned DataFrame using the original dataset.
- Converted budget and box_office columns into numeric data types.
- Replaced unavailable and invalid financial values with NaN instead of inventing replacement values.
- Removed (estimated) labels from box-office values while preserving the numerical amounts.
- Converted movie runtimes from hours and minutes into a new runtime_minutes column.
- Preserved the original run_time column and the original dataset.
- Exported the cleaned dataset as IMDB Top 250 Movies Cleaned.csv.

## Exploratory Data Analysis

### 1. Genre Distribution

- Extracted individual genres from the original comma-separated genre values.
- Removed unnecessary whitespace from genre names.
- Flattened the genre lists and calculated individual genre frequencies.
- Ranked genres by frequency.
- Created visualizations to examine the distribution of the top 10 genres.

### Key Findings

- Most frequent genre: Drama
- Second most frequent genre: Adventure
- Third most frequent genre: Crime

### Visualizations

- Top 10 genres — Horizontal Bar Chart
- Top 10 genres — Pie Chart

### Analytical Note

Movies can belong to multiple genres. Therefore, genre frequencies are not mutually exclusive, and their percentages need to be interpreted according to the chosen denominator.

## Rating Analysis

### 1. Descriptive Statistics
- Total movies analysed: 250
- Median IMDb rating: 8.2
- Q1 (25th percentile): 8.1
- Q3 (75th percentile): 8.4
- Interquartile Range (IQR): 0.3000000000000007
- Skewness: +1.458734966633795

### 2. Rating Distribution
- Created a histogram to examine the distribution of IMDb ratings.
- Added a vertical reference line to indicate the mean rating (clean_df["rating"].mean()).
- Created a box plot to examine the median, quartiles, spread and potential outliers.

### 3. Rating Comparisons
- Counted movies with ratings greater than or equal to 9.0 (count1=7).
- Counted movies with ratings below 8.0 (count2=0).
- Calculated the percentage of movies with ratings between 8.0 and 8.9 (inclusive) (count3=243, percentage=(count3/250)*10=97.2).

### 4. Key Findings
- The middle 50% of movies have ratings between 8.1 and 8.4.
- The IQR of 0.3 indicates a relatively narrow spread in the middle 50% of ratings.
- The median is closer to Q1 than Q3, indicating greater spread above the median within the middle 50%.
- The positive skewness value (+1.459) indicates a right-skewed rating distribution.
- The box plot shows potential outliers that should be examined further.

### 5. Visualizations
- IMDb Rating Distribution (Histogram)
- IMDb Rating Box Plot