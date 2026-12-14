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

## Questions for Analysis
1. Which genres are most common?
2. Which decades have the most movies?
3. How are IMDb ratings distributed?
4. Which directors appear most frequently?
5. Is there a relationship between runtime and rating?

## Pending Investigation
- Inspect currency symbols and formatting.
- Inspect runtime formats.
- Determine appropriate data types before cleaning.
