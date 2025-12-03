```markdown
# McLaren Formula 1 Performance Analysis

This project analyzes McLaren’s performance in Formula 1 using historical race data. It combines a reproducible analysis notebook with an interactive Streamlit dashboard to demonstrate practical data analysis and data app skills.

## Project Overview

The project focuses on four main questions:

- How has McLaren’s team performance (points and consistency) evolved over recent seasons?
- Which drivers contribute most to McLaren’s results over time?
- How do Lando Norris and Oscar Piastri compare in terms of points, finishes, and consistency?
- What race‑level patterns appear when looking at finishes, year‑over‑year change, and top‑five results?

The work includes data cleaning, exploratory data analysis, visualization, time‑based metrics, and an interactive dashboard.

## Repository Structure

```
f1-mclaren-performance-analysis/
├── mclaren_f1_performance_analysis.ipynb   # Main analysis notebook
├── dashboard/
│   ├── app.py                              # Streamlit dashboard
│   ├── cleandata.py                        # Script to create mclaren_cleaned.csv
│   └── run_dashboard.py                    # Helper to run Streamlit
├── data/                                   # Optional, may be .gitignored
│   └── mclaren_cleaned.csv                 # Output of cleandata.py
├── requirements.txt
└── README.md
```

## Data

- Source: public Formula 1 historical dataset from Kaggle (races, drivers, constructors, results, circuits).  
- Scope: race‑level results with points, finishing positions, dates, circuits, and driver and constructor information.  
- Pre‑processing (`dashboard/cleandata.py`):
  - Merge results, drivers, constructors, and races tables.
  - Filter rows where the constructor is McLaren.
  - Select key columns such as year, race name, driver, position, points, laps, date, and circuit.
  - Write `data/mclaren_cleaned.csv`, which is used by the notebook and the dashboard.

Raw Kaggle CSVs are not included in the repository; download them directly from Kaggle if you want to reproduce the pipeline.

## Methods

### 1. Data Loading and Cleaning

- Load raw F1 CSV files into pandas.
- Perform multi‑table joins to build a McLaren‑only race‑level dataset.
- Remove URL and other non‑analytic columns.
- Save the cleaned dataset as `mclaren_cleaned.csv` for reuse.

### 2. Exploratory Analysis and KPIs

- Inspect schema, missing values, and summary statistics.
- Compute team KPIs:
  - Total points
  - Total races
  - Average points per race
  - Average, best, and worst finish position
- Build driver‑level summaries (total races, total points, average position, total laps).
- Build season‑level summaries (total races, total points, average position) to identify best and worst years.

### 3. Visual Exploration

- Line charts of McLaren points per season.
- Cumulative points over time.
- Distribution plots for points per entry and finish positions.
- Bar charts of total points by driver.
- Combined chart of points vs average finish position per season.

### 4. Norris vs Piastri Comparison

- Filter `mclaren_cleaned.csv` to current McLaren drivers (Norris and Piastri).
- Compare:
  - Total races and total points
  - Average points per race
  - Average, best, and worst finishing positions
- Plot:
  - Seasonal points per driver
  - Cumulative points over time
  - Average finish position per season
  - Race‑by‑race finish positions

### 5. Advanced Metrics

- Year‑over‑year percentage change in McLaren’s total points.
- Driver consistency using standard deviation of points per race.
- Counts of top‑five finishes per driver.

## Interactive Streamlit Dashboard

The `dashboard` folder contains a Streamlit app that exposes the analysis as an interactive web interface.

Main features:

- Upload and validate a cleaned McLaren dataset (`mclaren_cleaned.csv`).
- Filter by year range and driver.
- Team‑level views:
  - Points per year
  - Cumulative points
  - Year‑over‑year percentage change
- Driver‑level views:
  - Points per year
  - Cumulative points
  - Year‑over‑year change
- Race‑level scatter plot of finish positions over time.
- Consistency and results summary:
  - Points standard deviation per driver
  - Total top‑five finishes per driver

### Running the Dashboard Locally

```
# Clone the repository
git clone https://github.com/<YOUR_USERNAME>/f1-mclaren-performance-analysis.git
cd f1-mclaren-performance-analysis

# Create and activate a virtual environment (recommended)
python -m venv .venv
source .venv/bin/activate  # Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Prepare cleaned data (place raw F1 CSVs next to cleandata.py, then run)
cd dashboard
python cleandata.py

# Run Streamlit app
python run_dashboard.py
# or
# streamlit run app.py
```

## Possible Extensions

- Add basic predictive models, for example forecasting points from qualifying position or laps.
- Extend the dashboard to include constructor comparisons beyond McLaren.
- Deploy the Streamlit app to a cloud service and link the live app in this README.
```

## Results (Example Highlights)

A few example insights from the current version of the project:

- McLaren’s total points show clear growth in the most recent seasons, with a notable jump in the last two years in both annual and cumulative points curves.  
- A small group of drivers account for the majority of McLaren’s historical points, with the top few drivers clearly separated from the rest in the total‑points chart.  
- The year‑over‑year points chart reveals several transition seasons with large positive or negative swings, aligning with major regulation or driver changes.  
- In the Norris vs Piastri comparison, one driver currently leads on total points while the other appears slightly more consistent based on standard deviation and top‑five finishes.

Update these bullets if your actual plots suggest more specific numbers or seasons.
