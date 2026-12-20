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
- Interquartile Range (IQR): 0.30
- Skewness: +1.4587

### 2. Rating Distribution
- Created a histogram to examine the distribution of IMDb ratings.
- Added a vertical reference line to indicate the mean rating (clean_df["rating"].mean()=8.3).
- Created a box plot to examine the median, quartiles, spread and potential outliers.

### 3. Rating Comparisons
- Counted movies with ratings greater than or equal to 9.0 (count1=7).
- Counted movies with ratings below 8.0 (count2=0).
- Calculated the percentage of movies with ratings between 8.0 and 8.9 (inclusive) (count3=243, percentage=(count3/250)*100=97.2%).

### 4. Key Findings
- The middle 50% of movies have ratings between 8.1 and 8.4.
- The IQR of 0.3 indicates a relatively narrow spread in the middle 50% of ratings.
- The median is closer to Q1 than Q3, indicating greater spread above the median within the middle 50%.
- The positive skewness value (+1.459) indicates a right-skewed rating distribution.
- The box plot shows potential outliers that should be examined further.

### 5. Visualizations
- IMDb Rating Distribution (Histogram)
- IMDb Rating Box Plot

## Runtime Analysis

### 1. Data Preparation

- The original `run_time` column contained movie durations in string format (e.g., `2h 10m`).
- Converted runtime values into a numerical `runtime_minutes` column for statistical analysis.
- Used regular expressions to extract hours and minutes independently, handling values containing only hours or only minutes.
- One missing runtime value (at index 76) was identified.
- Used a Google search to find the missing movie's runtime and verified the value from an online source.
- Updated the missing runtime to `2h 29m` (149 minutes).

### 2. Descriptive Statistics

A descriptive statistical analysis was performed on the `runtime_minutes` column.

| Total movies | 250 |
| Mean | 129.132 minutes |
| Median | 126.5 minutes |
| Standard deviation | 30.189 minutes |
| Minimum | 45 minutes |
| Maximum | 238 minutes |
| Q1 (25th percentile) | 107.25 minutes |
| Q3 (75th percentile) | 145.75 minutes |

### 3. Runtime Distribution

Movies were divided into three runtime categories:

| Runtime Category | Number of Movies | Percentage |
|---|---:|---:|
| ≤120 minutes | 102 | 40.8% |
| >120 and <180 minutes | 133 | 53.2% |
| ≥180 minutes | 15 | 6.0% |
| **Total** | **250** | **100%** |

**Key findings:**
- The largest category consists of movies with runtimes between 120 and 180 minutes, accounting for 53.2% of the dataset.
- 59.2% of movies have runtimes exceeding 120 minutes.
- Only 6% of movies have runtimes of at least 180 minutes.

### 4. Skewness Analysis

- Skewness: +0.686

The positive skewness indicates a right-skewed runtime distribution, meaning the distribution has a longer tail towards higher runtime values.

The mean runtime (129.132 minutes) is also greater than the median (126.5 minutes), which is consistent with positive skewness.

### 5. Outlier Detection (IQR Method)

The Interquartile Range method was used to identify potential outliers.

- Q1 = 107.25 minutes
- Q3 = 145.75 minutes
- IQR = 38.5 minutes

**Outlier boundaries:**
- Lower Bound = 49.5 minutes
- Upper Bound = 203.5 minutes

**Result:**
- Number of potential outliers detected: 6.
- The corresponding movie names and original runtime values were extracted for inspection.
- These observations were flagged statistically and should not automatically be considered data errors.

### 6. Visualizations

Two visualizations were created:

1. **Runtime Distribution Histogram:** Shows the frequency distribution of movie runtimes across 20 bins.
2. **Runtime Box Plot:** Illustrates the median, quartiles, spread and potential outliers.

### 7. Key Insights

- The average movie runtime is approximately 129 minutes (2 hours and 9 minutes).
- The median runtime is 126.5 minutes.
- Most movies have runtimes between approximately 107 and 146 minutes, representing the middle 50% of observations.
- A majority (59.2%) of movies run longer than two hours.
- The runtime distribution is positively skewed.
- Six potential outliers were identified using the IQR method and inspected separately.

## Overall Insights and Conclusion

### 1. Overall Findings

The analysis of IMDb Top 250 Movies revealed several patterns in the dataset:

- **Genre Distribution:** Drama, Adventure and Crime are among the most frequently represented genres in the dataset.
- **Release-Year Distribution:** Movies released from 1990 onwards account for 55.2% of the dataset. The 2000s have the highest representation, with 48 movies.
- **Rating Distribution:** The median IMDb rating is 8.2, and 97.2% of movies have ratings between 8.0 and 8.9. The rating distribution is positively skewed.
- **Runtime Distribution:** The average runtime is approximately 129 minutes. A majority of movies (59.2%) have runtimes exceeding 120 minutes.

### 2. Conclusion

This project explored the IMDb Top 250 Movies dataset through data inspection, cleaning, exploratory data analysis and visualization.

The analysis showed that the selected movies are generally highly rated, with most ratings concentrated between 8.0 and 8.9. Drama, Adventure and Crime are among the prominent genres, while movies released from the 1990s onwards make up a slightly larger share of the dataset.

Runtime analysis indicated that movies in the Top 250 are generally longer than two hours, with the majority falling between 120 and 180 minutes.

Overall, this project provided practical experience in data cleaning, handling missing and inconsistent values, extracting information from text, descriptive statistics, distribution analysis, outlier detection and data visualization using Python.

### 3. Limitations

- The dataset represents IMDb's Top 250 selection and does not represent all movies.
- Genre frequencies are not mutually exclusive because a movie can belong to multiple genres.
- Budget and box-office information contained missing or unavailable values.
- The 2020s represent an incomplete decade in the dataset.
- The findings describe patterns and associations within the dataset and do not establish causal relationships.