# ==========================================
# McLaren F1 Interactive Dashboard
# ==========================================

import streamlit as st
import pandas as pd
import plotly.express as px


# ------------------------------------------
# Helper Functions
# ------------------------------------------

def safe_hover_data(df: pd.DataFrame, expected_cols: list) -> list:
    """
    Return the subset of expected_cols that actually exist in df.
    This prevents Plotly from failing when a column is missing.
    """
    return [col for col in expected_cols if col in df.columns]


def safe_merge(df1: pd.DataFrame, df2: pd.DataFrame, on: str) -> pd.DataFrame:
    """
    Safely merge two DataFrames if the join column exists in both.
    If not, return the left DataFrame unchanged.
    """
    if on not in df1.columns or on not in df2.columns:
        return df1
    return df1.merge(df2, on=on, how="left")


# ------------------------------------------
# Streamlit Page Configuration
# ------------------------------------------

st.set_page_config(page_title="McLaren F1 Analysis", layout="wide")
st.title("McLaren Formula 1 Performance Dashboard")


# ------------------------------------------
# Dataset Upload
# ------------------------------------------

uploaded_file = st.file_uploader(
    "Upload your cleaned McLaren dataset (CSV)", type=["csv"]
)

if uploaded_file is not None:
    # Read and basic cleaning
    df = pd.read_csv(uploaded_file)
    df.columns = df.columns.str.strip()
    df["date"] = pd.to_datetime(df["date"], errors="coerce")

    st.success("Dataset loaded successfully.")

    # Optional data preview
    with st.expander("View sample data"):
        st.dataframe(df.head())

    # --------------------------------------
    # Filter Controls
    # --------------------------------------
    all_years = sorted(df["year"].dropna().unique())
    all_drivers = sorted(df["surname"].unique())

    year_range = st.slider(
        "Select year range:",
        int(min(all_years)),
        int(max(all_years)),
        (int(min(all_years)), int(max(all_years))),
    )

    selected_drivers = st.multiselect(
        "Select drivers:", all_drivers, default=["Norris", "Piastri"]
    )

    # Apply filters
    filtered_df = df[
        (df["year"] >= year_range[0])
        & (df["year"] <= year_range[1])
        & (df["surname"].isin(selected_drivers))
    ].copy()

    filtered_df["Driver"] = (
        filtered_df["forename"] + " " + filtered_df["surname"]
    )

    # --------------------------------------
    # Team-Level Analysis
    # --------------------------------------
    st.header("McLaren Team Performance Overview")

    team_yearly = (
        filtered_df.groupby("year")["points"]
        .sum()
        .reset_index()
        .rename(columns={"points": "Points"})
    )
    team_yearly["Cumulative_Points"] = team_yearly["Points"].cumsum()
    team_yearly["YoY_Change"] = team_yearly["Points"].pct_change() * 100
    team_yearly = team_yearly.fillna(0)

    hover_cols = safe_hover_data(
        team_yearly, ["year", "Points", "Cumulative_Points", "YoY_Change"]
    )

    fig_team = px.line(
        team_yearly,
        x="year",
        y="Points",
        markers=True,
        hover_data=hover_cols,
        title="McLaren Points per Year",
    )
    st.plotly_chart(fig_team, use_container_width=True)

    fig_cum = px.line(
        team_yearly,
        x="year",
        y="Cumulative_Points",
        markers=True,
        hover_data=hover_cols,
        title="Cumulative McLaren Points Over Time",
    )
    st.plotly_chart(fig_cum, use_container_width=True)

    fig_yoy = px.bar(
        team_yearly,
        x="year",
        y="YoY_Change",
        color="YoY_Change",
        hover_data=hover_cols,
        title="Year-over-Year Points Growth (%)",
        color_continuous_scale="RdBu",
    )
    st.plotly_chart(fig_yoy, use_container_width=True)

    # --------------------------------------
    # Driver-Level Analysis
    # --------------------------------------
    st.header("Driver Performance Comparison")

    driver_yearly = (
        filtered_df.groupby(["year", "Driver"])["points"]
        .sum()
        .reset_index()
        .rename(columns={"points": "Points"})
    )
    driver_yearly["Cumulative_Points"] = (
        driver_yearly.groupby("Driver")["Points"].cumsum()
    )
    driver_yearly["YoY_Change"] = (
        driver_yearly.groupby("Driver")["Points"].pct_change() * 100
    )
    driver_yearly = driver_yearly.fillna(0)

    hover_cols = safe_hover_data(
        driver_yearly, ["year", "Points", "Cumulative_Points", "YoY_Change"]
    )

    fig_driver = px.line(
        driver_yearly,
        x="year",
        y="Points",
        color="Driver",
        markers=True,
        hover_data=hover_cols,
        title="Driver Points per Year",
    )
    st.plotly_chart(fig_driver, use_container_width=True)

    fig_driver_cum = px.line(
        driver_yearly,
        x="year",
        y="Cumulative_Points",
        color="Driver",
        markers=True,
        hover_data=hover_cols,
        title="Cumulative Driver Points Over Time",
    )
    st.plotly_chart(fig_driver_cum, use_container_width=True)

    fig_driver_yoy = px.bar(
        driver_yearly,
        x="year",
        y="YoY_Change",
        color="Driver",
        barmode="group",
        hover_data=hover_cols,
        title="Driver Year-over-Year Points Change (%)",
    )
    st.plotly_chart(fig_driver_yoy, use_container_width=True)

    # --------------------------------------
    # Race-Level Analysis
    # --------------------------------------
    st.header("Race Performance Analysis")

    race_sorted = filtered_df.sort_values("date")
    hover_cols = safe_hover_data(race_sorted, ["year", "points", "grid"])

    fig_scatter = px.scatter(
        race_sorted,
        x="race_name",
        y="positionOrder",
        color="Driver",
        hover_data=hover_cols,
        title="Race Finishes (lower is better)",
    )
    fig_scatter.update_yaxes(autorange="reversed")
    fig_scatter.update_layout(xaxis=dict(tickangle=45))
    st.plotly_chart(fig_scatter, use_container_width=True)

    # --------------------------------------
    # Consistency and Top Finishes
    # --------------------------------------
    st.header("Consistency and Top Finishes")

    # Points standard deviation per driver (lower = more consistent)
    consistency = (
        filtered_df.groupby("Driver")["points"]
        .std()
        .reset_index()
        .rename(columns={"points": "Points_StdDev"})
    )

    hover_cols = safe_hover_data(consistency, ["Driver", "Points_StdDev"])

    fig_consistency = px.bar(
        consistency,
        x="Driver",
        y="Points_StdDev",
        color="Driver",
        hover_data=hover_cols,
        title="Points Consistency (Standard Deviation per Race)",
    )
    st.plotly_chart(fig_consistency, use_container_width=True)

    # Count top-5 finishes per driver
    top5_counts = (
        filtered_df.groupby("Driver")["positionOrder"]
        .apply(lambda s: (s <= 5).sum())
        .reset_index(name="Top5_Finishes")
    )

    hover_cols = safe_hover_data(top5_counts, ["Driver", "Top5_Finishes"])

    fig_top5 = px.bar(
        top5_counts,
        x="Driver",
        y="Top5_Finishes",
        color="Driver",
        hover_data=hover_cols,
        title="Total Top-5 Finishes per Driver",
    )
    st.plotly_chart(fig_top5, use_container_width=True)

else:
    st.info("Upload a cleaned McLaren dataset (CSV) to start the analysis.")
