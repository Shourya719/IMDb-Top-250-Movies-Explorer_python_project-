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