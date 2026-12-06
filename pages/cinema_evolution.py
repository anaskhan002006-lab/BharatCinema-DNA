import sqlite3
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st


# ============================================================
# PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Cinema Evolution | BharatCinema DNA",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="expanded",
)


# ============================================================
# DATABASE CONFIGURATION
# ============================================================

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "database" / "bharatcinema.db"

BG = "#090B10"
PANEL = "#151A24"
PANEL_ALT = "#1B2230"
GOLD = "#D9AE69"
GOLD_LIGHT = "#E8C58B"
TEXT = "#F4F0E8"
MUTED = "#AAB3C2"
PURPLE = "#B68ACB"
GRID = "rgba(174, 184, 200, 0.16)"


# ============================================================
# CUSTOM DESIGN
# ============================================================

st.markdown(
    f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@600;700&display=swap');

    .stApp {{
        background:
            radial-gradient(circle at 12% 0%, rgba(217,174,105,0.08), transparent 28%),
            linear-gradient(145deg, #090B10 0%, #0D1119 55%, #090B10 100%);
        color: {TEXT};
        font-family: 'DM Sans', sans-serif;
    }}

    [data-testid="stHeader"] {{
        background: rgba(9, 11, 16, 0.88);
    }}

    .block-container {{
        max-width: 1500px;
        padding-top: 2rem;
        padding-bottom: 3rem;
    }}

    section[data-testid="stSidebar"] {{
        background: #0D1119;
        border-right: 1px solid rgba(217,174,105,0.18);
    }}

    section[data-testid="stSidebar"] * {{
        color: {TEXT};
    }}

    .hero {{
        position: relative;
        overflow: hidden;
        padding: 42px 44px;
        border-radius: 20px;
        background:
            radial-gradient(circle at 88% 15%, rgba(217,174,105,0.16), transparent 27%),
            linear-gradient(120deg, #171923 0%, #211E27 55%, #171923 100%);
        border: 1px solid rgba(217,174,105,0.38);
        margin: 8px 0 28px 0;
        box-shadow: 0 18px 50px rgba(0,0,0,0.22);
    }}

    .eyebrow {{
        color: {GOLD};
        font-size: 12px;
        letter-spacing: 3.2px;
        font-weight: 700;
        text-transform: uppercase;
    }}

    .hero h1 {{
        font-family: 'Playfair Display', Georgia, serif;
        color: #FFF8EA;
        font-size: clamp(32px, 4vw, 48px);
        line-height: 1.15;
        margin: 15px 0 12px 0;
        font-weight: 700;
    }}

    .hero p {{
        color: #C1C7D1;
        font-size: 16px;
        line-height: 1.7;
        max-width: 760px;
        margin-bottom: 0;
    }}

    .section-heading {{
        display: flex;
        align-items: center;
        gap: 12px;
        color: {GOLD_LIGHT};
        font-size: 23px;
        font-weight: 700;
        margin: 34px 0 6px 0;
        letter-spacing: 0.2px;
    }}

    .section-kicker {{
        color: {MUTED};
        font-size: 13px;
        margin: 0 0 14px 0;
    }}

    .metric-card {{
        background: linear-gradient(145deg, {PANEL} 0%, #111722 100%);
        border: 1px solid rgba(174,184,200,0.18);
        border-top: 2px solid rgba(217,174,105,0.72);
        border-radius: 15px;
        padding: 19px 20px;
        min-height: 112px;
        box-shadow: 0 10px 26px rgba(0,0,0,0.16);
    }}

    .metric-label {{
        color: {MUTED};
        font-size: 11px;
        letter-spacing: 1.5px;
        font-weight: 700;
    }}

    .metric-value {{
        color: {GOLD_LIGHT};
        font-size: 29px;
        line-height: 1.3;
        font-weight: 700;
        margin-top: 9px;
        font-variant-numeric: tabular-nums;
    }}

    div[data-testid="stMetric"] {{
        background: {PANEL};
        border: 1px solid rgba(174,184,200,0.16);
        border-radius: 14px;
        padding: 16px 18px;
    }}

    div[data-testid="stMetricLabel"] p {{
        color: {MUTED} !important;
        font-size: 12px !important;
        font-weight: 600 !important;
    }}

    div[data-testid="stMetricValue"] {{
        color: {GOLD_LIGHT} !important;
        font-size: 27px !important;
    }}

    .stTextInput input, .stSelectbox div[data-baseweb="select"],
    .stMultiSelect div[data-baseweb="select"] {{
        background: #151A24 !important;
        color: {TEXT} !important;
        border-color: #394354 !important;
    }}

    .stButton button {{
        border: 1px solid rgba(217,174,105,0.5);
        background: #24202A;
        color: {GOLD_LIGHT};
        border-radius: 10px;
    }}

    div[data-testid="stDataFrame"] {{
        border: 1px solid rgba(174,184,200,0.18);
        border-radius: 12px;
        overflow: hidden;
    }}

    .footer {{
        text-align: center;
        color: #8993A4;
        padding: 24px 10px 8px 10px;
        font-size: 11px;
        line-height: 1.9;
        letter-spacing: 1.2px;
    }}

    .empty-state {{
        background: {PANEL};
        border: 1px dashed #465064;
        border-radius: 12px;
        padding: 20px;
        color: {MUTED};
    }}

    </style>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# DATA LOADER
# ============================================================

@st.cache_data(show_spinner="Loading cinema database...")
def load_movies(db_path: str, modified_time: float) -> pd.DataFrame:
    """Load movie records from the local SQLite database."""
    del modified_time  # Included in the cache key to refresh after DB changes.

    if not Path(db_path).exists():
        return pd.DataFrame()

    try:
        with sqlite3.connect(db_path) as connection:
            return pd.read_sql_query("SELECT * FROM movies", connection)
    except (sqlite3.Error, pd.errors.DatabaseError) as error:
        st.error(f"Unable to read the cinema database: {error}")
        return pd.DataFrame()


def first_existing_column(frame: pd.DataFrame, candidates: list[str]):
    """Return the first matching column name from a list of alternatives."""
    for column in candidates:
        if column in frame.columns:
            return column
    return None


def section_heading(number: str, title: str, subtitle: str = ""):
    st.markdown(
        f'<div class="section-heading">{number} / {title}</div>',
        unsafe_allow_html=True,
    )
    if subtitle:
        st.markdown(
            f'<div class="section-kicker">{subtitle}</div>',
            unsafe_allow_html=True,
        )


def style_chart(fig, height: int = 420):
    """Apply a consistent high-contrast layout to every Plotly chart."""
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(
            family="DM Sans, Arial, sans-serif",
            size=14,
            color=TEXT,
        ),
        title=dict(
            x=0.02,
            xanchor="left",
            font=dict(size=19, color="#F5EAD7"),
            pad=dict(t=12, b=18),
        ),
        height=height,
        margin=dict(l=28, r=28, t=76, b=52),
        hoverlabel=dict(
            bgcolor="#202938",
            bordercolor=GOLD,
            font=dict(color=TEXT, size=13, family="DM Sans, Arial"),
        ),
        legend=dict(
            font=dict(size=12, color=TEXT),
            bgcolor="rgba(0,0,0,0)",
        ),
    )
    fig.update_xaxes(
        showgrid=True,
        gridcolor=GRID,
        zeroline=False,
        tickfont=dict(size=12, color="#D6DCE5"),
        title_font=dict(size=13, color="#D6DCE5"),
        automargin=True,
    )
    fig.update_yaxes(
        showgrid=True,
        gridcolor=GRID,
        zeroline=False,
        tickfont=dict(size=12, color="#D6DCE5"),
        title_font=dict(size=13, color="#D6DCE5"),
        automargin=True,
    )
    return fig


# ============================================================
# LOAD AND VALIDATE DATA
# ============================================================

if not DB_PATH.exists():
    st.error(f"Cinema database not found at: {DB_PATH}")
    st.info(
        "Check that bharatcinema.db is inside the project's "
        "'database' folder."
    )
    st.stop()

df = load_movies(str(DB_PATH), DB_PATH.stat().st_mtime)

if df.empty:
    st.warning("No movie records were found in the database.")
    st.stop()

# Resolve column names without changing the underlying database.
title_col = first_existing_column(df, ["Name", "Title", "Movie"])
year_col = first_existing_column(df, ["Year", "Release_Year"])
rating_col = first_existing_column(df, ["Rating", "IMDb_Rating"])
votes_col = first_existing_column(df, ["Votes", "Vote_Count"])
director_col = first_existing_column(df, ["Director", "Director_Name"])
genre_col = first_existing_column(df, ["Primary_Genre", "Genre", "Genres"])
decade_col = first_existing_column(df, ["Decade"])

if year_col:
    df[year_col] = pd.to_numeric(df[year_col], errors="coerce")
if rating_col:
    df[rating_col] = pd.to_numeric(df[rating_col], errors="coerce")
if votes_col:
    df[votes_col] = pd.to_numeric(df[votes_col], errors="coerce")

if decade_col:
    df["_Decade"] = pd.to_numeric(df[decade_col], errors="coerce")
elif year_col:
    df["_Decade"] = (df[year_col] // 10) * 10
else:
    df["_Decade"] = pd.NA

if year_col:
    valid_movies = df.dropna(subset=[year_col]).copy()
    valid_movies = valid_movies[
        valid_movies[year_col].between(1900, 2030)
    ].copy()
else:
    valid_movies = df.copy()

# A stable internal genre field lets the page support either source schema.
if genre_col:
    valid_movies["_Genre"] = valid_movies[genre_col].fillna("").astype(str)
else:
    valid_movies["_Genre"] = ""

if director_col:
    valid_movies["_Director"] = valid_movies[director_col]
else:
    valid_movies["_Director"] = pd.NA

if title_col:
    valid_movies["_Title"] = valid_movies[title_col].fillna("").astype(str)
else:
    valid_movies["_Title"] = ""


# ============================================================
# SIDEBAR FILTERS
# ============================================================

st.sidebar.markdown("## 🎞️ CINEMA FILTERS")
st.sidebar.caption("Refine the dataset to explore specific periods and genres.")

filtered = valid_movies.copy()

if year_col and not valid_movies[year_col].dropna().empty:
    min_year = int(valid_movies[year_col].min())
    max_year = int(valid_movies[year_col].max())

    if min_year < max_year:
        year_range = st.sidebar.slider(
            "Release year",
            min_value=min_year,
            max_value=max_year,
            value=(min_year, max_year),
            step=1,
        )
        filtered = filtered[
            filtered[year_col].between(year_range[0], year_range[1])
        ].copy()
    else:
        st.sidebar.caption(f"Available release year: {min_year}")

if genre_col:
    available_genres = sorted(
        genre for genre in filtered["_Genre"].dropna().unique()
        if genre.strip()
    )
    selected_genres = st.sidebar.multiselect(
        "Primary genre",
        options=available_genres,
        default=[],
    )
    if selected_genres:
        filtered = filtered[
            filtered["_Genre"].isin(selected_genres)
        ].copy()
else:
    st.sidebar.caption("Genre filter unavailable: no genre column was found.")

st.sidebar.markdown("---")
st.sidebar.caption(f"Database records: {len(df):,}")
st.sidebar.caption(f"Records after filters: {len(filtered):,}")


# ============================================================
# HERO SECTION
# ============================================================

st.markdown(
    """
    <div class="hero">
        <div class="eyebrow">BHARATCINEMA DNA&nbsp; / &nbsp;INTELLIGENCE MODULE 01</div>
        <h1>The Evolution of Indian Cinema.</h1>
        <p>
            Explore the transformation of Indian filmmaking through decades,
            genres, directors and audience ratings. Discover the patterns
            shaping India's cinematic journey.
        </p>
    </div>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# KEY METRICS
# ============================================================

total_movies = len(filtered)

average_rating = (
    filtered[rating_col].mean()
    if rating_col and not filtered.empty
    else float("nan")
)

total_directors = (
    filtered["_Director"].dropna().nunique()
    if director_col
    else 0
)

decades_covered = filtered["_Decade"].dropna().nunique()

m1, m2, m3, m4 = st.columns(4)

metric_items = [
    (m1, "MOVIES ANALYZED", f"{total_movies:,}"),
    (
        m2,
        "AVERAGE RATING",
        f"{average_rating:.2f}/10" if pd.notna(average_rating) else "N/A",
    ),
    (m3, "DIRECTORS", f"{total_directors:,}" if director_col else "N/A"),
    (m4, "DECADES COVERED", f"{decades_covered:,}"),
]

for column, label, value in metric_items:
    with column:
        st.markdown(
            f"""
            <div class="metric-card">
                <div class="metric-label">{label}</div>
                <div class="metric-value">{value}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )


if filtered.empty:
    st.warning("No movies match the selected filters. Adjust the filters in the sidebar.")
    st.stop()


# ============================================================
# 01 / MOVIE PRODUCTION BY DECADE
# ============================================================

section_heading(
    "01",
    "Cinema Through Decades",
    "Track the volume of films represented in the selected release period.",
)

decade_data = (
    filtered.dropna(subset=["_Decade"])
    .groupby("_Decade")
    .size()
    .reset_index(name="Movie Count")
    .sort_values("_Decade")
)

if not decade_data.empty:
    decade_data["Decade Label"] = (
        decade_data["_Decade"].astype(int).astype(str) + "s"
    )

    fig_decade = px.bar(
        decade_data,
        x="Decade Label",
        y="Movie Count",
        text="Movie Count",
        title="Indian Film Production Across Decades",
        labels={
            "Decade Label": "Release decade",
            "Movie Count": "Number of movies",
        },
        color_discrete_sequence=[GOLD],
        hover_data={"_Decade": False, "Movie Count": ":,"},
    )
    fig_decade.update_traces(
        texttemplate="%{text:,}",
        textposition="outside",
        textfont=dict(size=13, color="#F7E9CE"),
        marker_line_width=0,
        cliponaxis=False,
        hovertemplate="<b>%{x}</b><br>Movies: %{y:,}<extra></extra>",
    )
    fig_decade.update_yaxes(
        rangemode="tozero",
        title="Number of movies",
        tickformat=",",
    )
    fig_decade.update_xaxes(title="Release decade", type="category")
    style_chart(fig_decade, height=430)
    st.plotly_chart(
        fig_decade,
        use_container_width=True,
        config={"displaylogo": False, "responsive": True},
    )
else:
    st.markdown(
        '<div class="empty-state">Decade analysis is unavailable because release-year data is missing.</div>',
        unsafe_allow_html=True,
    )


# ============================================================
# 02 / GENRE ANALYSIS
# ============================================================

section_heading(
    "02",
    "Genre Intelligence",
    "See which genres appear most frequently in the filtered cinema dataset.",
)

if genre_col:
    genre_data = (
        filtered["_Genre"]
        .replace("", pd.NA)
        .dropna()
        .value_counts()
        .head(12)
        .sort_values(ascending=True)
        .reset_index()
    )
    genre_data.columns = ["Genre", "Movie Count"]

    if not genre_data.empty:
        fig_genre = px.bar(
            genre_data,
            x="Movie Count",
            y="Genre",
            orientation="h",
            text="Movie Count",
            title="Most Common Indian Film Genres",
            labels={
                "Movie Count": "Number of movies",
                "Genre": "Primary genre",
            },
            color_discrete_sequence=[PURPLE],
        )
        fig_genre.update_traces(
            texttemplate="%{text:,}",
            textposition="outside",
            textfont=dict(size=12, color="#F2E8F7"),
            cliponaxis=False,
            marker_line_width=0,
            hovertemplate="<b>%{y}</b><br>Movies: %{x:,}<extra></extra>",
        )
        fig_genre.update_xaxes(
            rangemode="tozero",
            title="Number of movies",
            tickformat=",",
        )
        fig_genre.update_yaxes(
            title="Genre",
            categoryorder="array",
            categoryarray=genre_data["Genre"].tolist(),
        )
        style_chart(fig_genre, height=max(390, 34 * len(genre_data) + 150))
        st.plotly_chart(
            fig_genre,
            use_container_width=True,
            config={"displaylogo": False, "responsive": True},
        )
    else:
        st.markdown(
            '<div class="empty-state">No genre records are available for the selected filters.</div>',
            unsafe_allow_html=True,
        )
else:
    st.markdown(
        '<div class="empty-state">Genre analysis is unavailable because the database has no recognized genre column.</div>',
        unsafe_allow_html=True,
    )


# ============================================================
# 03 / AUDIENCE RATING ANALYSIS
# ============================================================

section_heading(
    "03",
    "Audience Rating Intelligence",
    "Compare average audience ratings across release decades.",
)

if rating_col:
    rating_data = filtered.dropna(subset=[rating_col, "_Decade"]).copy()

    if not rating_data.empty:
        rating_by_decade = (
            rating_data.groupby("_Decade")[rating_col]
            .agg(["mean", "count"])
            .reset_index()
            .sort_values("_Decade")
        )
        rating_by_decade["Decade Label"] = (
            rating_by_decade["_Decade"].astype(int).astype(str) + "s"
        )

        fig_rating = px.line(
            rating_by_decade,
            x="Decade Label",
            y="mean",
            markers=True,
            title="Average IMDb Rating Across Decades",
            labels={
                "Decade Label": "Release decade",
                "mean": "Average rating",
            },
            custom_data=["count"],
        )
        fig_rating.update_traces(
            line=dict(color=GOLD, width=3),
            marker=dict(
                size=11,
                color=GOLD_LIGHT,
                line=dict(color="#090B10", width=2),
            ),
            mode="lines+markers+text",
            text=rating_by_decade["mean"].map(lambda value: f"{value:.2f}"),
            textposition="top center",
            textfont=dict(size=12, color="#F7E9CE"),
            hovertemplate=(
                "<b>%{x}</b><br>"
                "Average rating: %{y:.2f}/10<br>"
                "Movies included: %{customdata[0]:,}"
                "<extra></extra>"
            ),
        )
        fig_rating.update_yaxes(
            range=[0, 10],
            title="Average rating (out of 10)",
            dtick=1,
        )
        fig_rating.update_xaxes(title="Release decade", type="category")
        style_chart(fig_rating, height=430)
        st.plotly_chart(
            fig_rating,
            use_container_width=True,
            config={"displaylogo": False, "responsive": True},
        )
    else:
        st.markdown(
            '<div class="empty-state">Rating analysis needs both valid rating and decade values.</div>',
            unsafe_allow_html=True,
        )
else:
    st.markdown(
        '<div class="empty-state">Rating analysis is unavailable because no recognized rating column was found.</div>',
        unsafe_allow_html=True,
    )


# ============================================================
# 04 / DIRECTOR INTELLIGENCE
# ============================================================

section_heading(
    "04",
    "Director Intelligence",
    "Directors with the highest number of movie records in the current selection.",
)

if director_col:
    director_data = (
        filtered["_Director"]
        .dropna()
        .astype(str)
        .str.strip()
    )
    director_data = director_data[director_data.ne("")]
    director_data = (
        director_data.value_counts()
        .head(10)
        .rename_axis("Director")
        .reset_index(name="Movies Directed")
    )

    if not director_data.empty:
        st.dataframe(
            director_data,
            use_container_width=True,
            hide_index=True,
            column_config={
                "Director": st.column_config.TextColumn("Director", width="large"),
                "Movies Directed": st.column_config.NumberColumn(
                    "Movies Directed", format="%d"
                ),
            },
        )
    else:
        st.markdown(
            '<div class="empty-state">No director records are available for this selection.</div>',
            unsafe_allow_html=True,
        )
else:
    st.markdown(
        '<div class="empty-state">Director analysis is unavailable because no director column was found.</div>',
        unsafe_allow_html=True,
    )


# ============================================================
# 05 / CINEMA DATA EXPLORER
# ============================================================

section_heading(
    "05",
    "Cinema Data Explorer",
    "Search movie titles and inspect the underlying records.",
)

search_query = st.text_input(
    "Search Indian movies by title",
    placeholder="Enter a movie title...",
)

if search_query.strip():
    if title_col:
        results = filtered[
            filtered["_Title"].str.contains(
                search_query.strip(),
                case=False,
                na=False,
                regex=False,
            )
        ].copy()
    else:
        results = pd.DataFrame()

    st.caption(f"{len(results):,} matching movie(s) found.")

    if not results.empty:
        preferred_columns = [
            title_col,
            year_col,
            genre_col,
            rating_col,
            director_col,
            votes_col,
        ]
        display_columns = [
            column for column in preferred_columns
            if column and column in results.columns
        ]
        display_columns = list(dict.fromkeys(display_columns))

        st.dataframe(
            results[display_columns],
            use_container_width=True,
            hide_index=True,
        )
    else:
        st.info("No matching movie title was found in the filtered records.")
else:
    st.caption("Showing a sample of the filtered cinema database.")

    preferred_columns = [
        title_col,
        year_col,
        genre_col,
        rating_col,
        director_col,
        votes_col,
    ]
    display_columns = [
        column for column in preferred_columns
        if column and column in filtered.columns
    ]
    display_columns = list(dict.fromkeys(display_columns))

    if not display_columns:
        display_columns = filtered.columns.tolist()

    st.dataframe(
        filtered[display_columns].head(100),
        use_container_width=True,
        hide_index=True,
    )


# ============================================================
# FOOTER
# ============================================================

st.markdown(
    """
    <hr style="border-color: rgba(217,174,105,0.22); margin-top: 42px;">
    <div class="footer">
        <strong style="color:#D9AE69;">BHARATCINEMA DNA</strong><br>
        INDIAN CINEMA INTELLIGENCE<br>
        POWERED BY PYTHON · PANDAS · PLOTLY · SQLITE
    </div>
    """,
    unsafe_allow_html=True,
)
