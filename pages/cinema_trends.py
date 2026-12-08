
import sqlite3
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st


# ============================================================
# 1. PAGE CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Cinema Trends | BharatCinema DNA",
    page_icon="📈",
    layout="wide",
    initial_sidebar_state="expanded",
)

BASE_DIR = Path(__file__).resolve().parent.parent

DB_PATH = BASE_DIR / "database" / "bharatcinema.db"
CSV_PATH = BASE_DIR / "data" / "processed" / "indian_movies_cleaned.csv"

GOLD = "#D9AE69"
GOLD_LIGHT = "#E8C58B"
PURPLE = "#B68ACB"
TEXT = "#F4F0E8"
MUTED = "#C5CEDB"
GRID = "rgba(255,255,255,0.14)"


# ============================================================
# 2. CUSTOM CSS
# ============================================================

st.markdown(
    f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@600;700&display=swap');

    .stApp {{
        background:
            radial-gradient(circle at 12% 0%, rgba(217,174,105,.08), transparent 28%),
            linear-gradient(145deg,#090B10,#0D1119 55%,#090B10);
        color:{TEXT};
        font-family:'DM Sans',sans-serif;
    }}

    [data-testid="stHeader"] {{
        background:rgba(9,11,16,.88);
    }}

    .block-container {{
        max-width:1500px;
        padding-top:2rem;
        padding-bottom:3rem;
    }}

    section[data-testid="stSidebar"] {{
        background:#0D1119;
        border-right:1px solid rgba(217,174,105,.18);
    }}

    section[data-testid="stSidebar"] * {{
        color:{TEXT};
    }}

    /* HERO */

    .hero {{
        padding:42px;
        border-radius:20px;
        background:
            radial-gradient(circle at 88% 15%,rgba(217,174,105,.16),transparent 27%),
            linear-gradient(120deg,#171923,#211E27 55%,#171923);
        border:1px solid rgba(217,174,105,.38);
        margin-bottom:28px;
        box-shadow:0 18px 50px rgba(0,0,0,.22);
    }}

    .eyebrow {{
        color:{GOLD};
        font-size:11px;
        letter-spacing:3px;
        font-weight:700;
    }}

    .hero h1 {{
        font-family:'Playfair Display',Georgia,serif;
        color:#FFF8EA;
        font-size:clamp(32px,4vw,46px);
        margin:14px 0 10px;
        line-height:1.2;
    }}

    .hero p {{
        color:#E0E4EB;
        font-size:15px;
        line-height:1.8;
        max-width:850px;
    }}

    /* SECTION HEADINGS */

    .section-heading {{
        color:{GOLD_LIGHT} !important;
        font-size:22px;
        font-weight:700;
        margin:30px 0 5px;
    }}

    .section-subtitle {{
        color:{MUTED} !important;
        font-size:13px;
        margin-bottom:15px;
    }}

    /* KPI CARDS */

    .metric-card {{
        background:linear-gradient(145deg,#151A24,#111722);
        border:1px solid rgba(174,184,200,.22);
        border-top:2px solid {GOLD};
        border-radius:14px;
        padding:18px;
        min-height:108px;
    }}

    .metric-label {{
        color:{MUTED};
        font-size:10px;
        letter-spacing:1.3px;
        font-weight:700;
    }}

    .metric-value {{
        color:{GOLD_LIGHT};
        font-size:27px;
        font-weight:700;
        margin-top:10px;
    }}

    /* INPUT LABELS */

    div[data-testid="stSelectbox"] label,
    div[data-testid="stMultiSelect"] label,
    div[data-testid="stSlider"] label {{
        color:{GOLD_LIGHT} !important;
        font-weight:600 !important;
    }}

    /* SELECT BOXES */

    .stSelectbox div[data-baseweb="select"],
    .stMultiSelect div[data-baseweb="select"] {{
        background:#151A24 !important;
        color:#FFFFFF !important;
        border-color:#394354 !important;
    }}

    /* DOWNLOAD BUTTON */

    div[data-testid="stDownloadButton"] button {{
        background:linear-gradient(135deg,#D9AE69,#E8C58B) !important;
        color:#111111 !important;
        border:1px solid #D9AE69 !important;
        border-radius:9px !important;
        font-weight:700 !important;
        opacity:1 !important;
    }}

    div[data-testid="stDownloadButton"] button * {{
        color:#111111 !important;
        -webkit-text-fill-color:#111111 !important;
        opacity:1 !important;
    }}

    div[data-testid="stDownloadButton"] button:hover {{
        background:#F0D5A5 !important;
        border-color:#F0D5A5 !important;
    }}

    /* TABLE */

    div[data-testid="stDataFrame"] {{
        border:1px solid {GOLD} !important;
        border-radius:10px !important;
    }}

    /* CAPTIONS */

    [data-testid="stCaptionContainer"],
    [data-testid="stCaptionContainer"] p {{
        color:{MUTED} !important;
    }}

    /* FOOTER */

    .footer {{
        text-align:center;
        color:{MUTED};
        padding:30px 10px 8px;
        font-size:10px;
        letter-spacing:1.3px;
    }}

    </style>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# 3. DATA LOADING
# ============================================================

@st.cache_data(show_spinner="Analysing Indian cinema trends...")
def load_data(db_path, csv_path, db_mtime, csv_mtime):

    del db_mtime, csv_mtime

    database = Path(db_path)
    csv_file = Path(csv_path)

    # Try SQLite database first
    if database.exists():

        try:
            with sqlite3.connect(database) as conn:

                tables = pd.read_sql_query(
                    """
                    SELECT name
                    FROM sqlite_master
                    WHERE type='table'
                    AND name='movies'
                    """,
                    conn,
                )

                if not tables.empty:

                    result = pd.read_sql_query(
                        "SELECT * FROM movies",
                        conn,
                    )

                    if not result.empty:
                        return result

        except (sqlite3.Error, pd.errors.DatabaseError):
            pass

    # CSV fallback
    if csv_file.exists():

        try:
            return pd.read_csv(csv_file)

        except (
            OSError,
            pd.errors.ParserError,
            UnicodeDecodeError,
        ) as error:

            st.error(f"Dataset loading error: {error}")
            return pd.DataFrame()

    return pd.DataFrame()


def find_column(df, *names):

    columns = {
        str(col).strip().lower(): col
        for col in df.columns
    }

    for name in names:

        if name.lower() in columns:
            return columns[name.lower()]

    return None


# ============================================================
# 4. SECTION HEADING
# ============================================================

def heading(number, title, subtitle):

    st.markdown(
        f'<div class="section-heading">{number} / {title}</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        f'<div class="section-subtitle">{subtitle}</div>',
        unsafe_allow_html=True,
    )


# ============================================================
# 5. KPI CARD
# ============================================================

def metric(label, value):

    st.markdown(
        f"""
        <div class="metric-card">
            <div class="metric-label">{label}</div>
            <div class="metric-value">{value}</div>
        </div>
        """,
        unsafe_allow_html=True,
    )


# ============================================================
# 6. HIGH-CONTRAST CHART STYLE
# ============================================================

def style_chart(fig, height=400):

    fig.update_layout(
        template="plotly_dark",

        paper_bgcolor="#0D1119",
        plot_bgcolor="#0D1119",

        font=dict(
            family="DM Sans, Arial",
            size=14,
            color="#F4F0E8",
        ),

        title=dict(
            font=dict(
                size=20,
                color="#E8C58B",
            ),
            x=0.02,
            xanchor="left",
        ),

        height=height,

        margin=dict(
            l=45,
            r=35,
            t=70,
            b=55,
        ),

        hoverlabel=dict(
            bgcolor="#202938",
            bordercolor="#D9AE69",
            font=dict(
                color="#FFFFFF",
                size=14,
            ),
        ),

        legend=dict(
            font=dict(
                color="#F4F0E8",
                size=13,
            ),
            bgcolor="rgba(21,26,36,0.8)",
            bordercolor="rgba(217,174,105,0.2)",
            borderwidth=1,
        ),
    )

    fig.update_xaxes(
        title_font=dict(
            color="#E8C58B",
            size=14,
        ),
        tickfont=dict(
            color="#F4F0E8",
            size=12,
        ),
        gridcolor="rgba(255,255,255,0.14)",
        zerolinecolor="rgba(255,255,255,0.2)",
        linecolor="rgba(255,255,255,0.25)",
    )

    fig.update_yaxes(
        title_font=dict(
            color="#E8C58B",
            size=14,
        ),
        tickfont=dict(
            color="#F4F0E8",
            size=12,
        ),
        gridcolor="rgba(255,255,255,0.14)",
        zerolinecolor="rgba(255,255,255,0.2)",
        linecolor="rgba(255,255,255,0.25)",
    )

    return fig


# ============================================================
# 7. LOAD DATASET
# ============================================================

db_mtime = DB_PATH.stat().st_mtime if DB_PATH.exists() else 0
csv_mtime = CSV_PATH.stat().st_mtime if CSV_PATH.exists() else 0

df = load_data(
    str(DB_PATH),
    str(CSV_PATH),
    db_mtime,
    csv_mtime,
)

if df.empty:

    st.error("No movie dataset was found.")
    st.stop()


# ============================================================
# 8. DETECT COLUMNS
# ============================================================

title_col = find_column(df, "Name", "Title", "Movie")
year_col = find_column(df, "Year", "Release_Year")
genre_col = find_column(df, "Primary_Genre", "Genre", "Genres")
rating_col = find_column(df, "Rating", "IMDb_Rating")
duration_col = find_column(df, "Duration", "Runtime")
votes_col = find_column(df, "Votes", "Vote_Count")

if not title_col or not year_col:

    st.error(
        "The movie title or release year column is missing."
    )

    st.write("Available columns:", list(df.columns))
    st.stop()


# ============================================================
# 9. DATA PREPARATION
# ============================================================

data = df.copy()

for col in [
    year_col,
    rating_col,
    duration_col,
    votes_col,
]:

    if col:
        data[col] = pd.to_numeric(
            data[col],
            errors="coerce",
        )

data["_Title"] = (
    data[title_col]
    .fillna("")
    .astype(str)
)

data["_Year"] = data[year_col]

data["_Genre"] = (
    data[genre_col]
    .fillna("")
    .astype(str)
    .str.strip()
    if genre_col
    else "Unknown"
)

data["_Rating"] = (
    data[rating_col]
    if rating_col
    else pd.NA
)

data["_Duration"] = (
    data[duration_col]
    if duration_col
    else pd.NA
)

data = data[
    data["_Year"].between(1900, 2030)
].copy()

data["_Decade"] = (
    data["_Year"] // 10
) * 10

if data.empty:

    st.warning(
        "No valid release-year records are available."
    )

    st.stop()


# ============================================================
# 10. HERO SECTION
# ============================================================

st.html("""
<div class="hero">
    <div class="eyebrow">
        BHARATCINEMA DNA / INTELLIGENCE MODULE 02
    </div>

    <h1>Discover the Trends of Indian Cinema.</h1>

    <p>
        Explore the evolution of Indian filmmaking through
        production patterns, genre popularity, audience ratings
        and movie duration across different eras.
    </p>
</div>
""")


# ============================================================
# 11. SIDEBAR FILTERS
# ============================================================

st.sidebar.markdown("## 📈 CINEMA TREND FILTERS")

st.sidebar.caption(
    "Explore selected periods and genres."
)

year_min = int(data["_Year"].min())
year_max = int(data["_Year"].max())

year_range = st.sidebar.slider(
    "Release year",
    min_value=year_min,
    max_value=year_max,
    value=(year_min, year_max),
)

filtered = data[
    data["_Year"].between(*year_range)
].copy()


# Genre filter
if genre_col:

    available_genres = sorted(
        genre
        for genre in filtered["_Genre"].unique()
        if genre and genre.lower() != "nan"
    )

    selected_genres = st.sidebar.multiselect(
        "Primary genre",
        available_genres,
        default=[],
    )

    if selected_genres:

        filtered = filtered[
            filtered["_Genre"].isin(selected_genres)
        ]


st.sidebar.markdown("---")

st.sidebar.caption(
    f"Dataset records: {len(data):,}"
)

st.sidebar.caption(
    f"Records in view: {len(filtered):,}"
)


if filtered.empty:

    st.warning(
        "No records match the selected filters."
    )

    st.stop()


# ============================================================
# 12. KEY PERFORMANCE INDICATORS
# ============================================================

average_rating = filtered["_Rating"].mean()
average_duration = filtered["_Duration"].mean()

yearly_counts = filtered.groupby("_Year").size()

peak_year = (
    int(yearly_counts.idxmax())
    if not yearly_counts.empty
    else "N/A"
)

c1, c2, c3, c4 = st.columns(4)

with c1:
    metric(
        "MOVIES ANALYSED",
        f"{len(filtered):,}",
    )

with c2:
    metric(
        "AVERAGE RATING",
        f"{average_rating:.2f}/10"
        if pd.notna(average_rating)
        else "N/A",
    )

with c3:
    metric(
        "AVERAGE DURATION",
        f"{average_duration:.0f} min"
        if pd.notna(average_duration)
        else "N/A",
    )

with c4:
    metric(
        "PEAK PRODUCTION YEAR",
        str(peak_year),
    )


# ============================================================
# 13. ANNUAL PRODUCTION TRENDS
# ============================================================

heading(
    "01",
    "Annual Production Trends",
    "Examine the number of movie records by release year.",
)

yearly = (
    filtered.groupby("_Year")
    .size()
    .reset_index(name="Movies")
    .sort_values("_Year")
)

fig = px.area(
    yearly,
    x="_Year",
    y="Movies",
    title="Indian Movie Records Across Years",
    color_discrete_sequence=[GOLD],
)

fig.update_traces(
    line=dict(
        width=3,
        color=GOLD,
    ),
    fillcolor="rgba(217,174,105,0.20)",
    hovertemplate=(
        "Year: %{x:.0f}<br>"
        "Movie records: %{y:,}"
        "<extra></extra>"
    ),
)

fig.update_xaxes(title="Release year")
fig.update_yaxes(title="Movie records")

st.plotly_chart(
    style_chart(fig, 430),
    use_container_width=True,
    config={"displaylogo": False},
)


# ============================================================
# 14. DECADE COMPARISON
# ============================================================

heading(
    "02",
    "Decade Comparison",
    "Compare the volume of movie records across cinema eras.",
)

decade_data = (
    filtered.groupby("_Decade")
    .size()
    .reset_index(name="Movies")
    .sort_values("_Decade")
)

decade_data["Decade"] = (
    decade_data["_Decade"]
    .astype(int)
    .astype(str)
    + "s"
)

fig = px.bar(
    decade_data,
    x="Decade",
    y="Movies",
    text="Movies",
    title="Movie Records by Decade",
    color_discrete_sequence=[PURPLE],
)

fig.update_traces(
    textposition="outside",
    textfont=dict(
        color="#FFFFFF",
        size=12,
    ),
    hovertemplate=(
        "Decade: %{x}<br>"
        "Movie records: %{y:,}"
        "<extra></extra>"
    ),
)

st.plotly_chart(
    style_chart(fig, 410),
    use_container_width=True,
    config={"displaylogo": False},
)


# ============================================================
# 15. GENRE POPULARITY OVER TIME
# ============================================================

heading(
    "03",
    "Genre Popularity Over Time",
    "See how the representation of major genres changes by decade.",
)

genre_trends = (
    filtered[
        filtered["_Genre"].ne("")
        & filtered["_Genre"].str.lower().ne("nan")
    ]
    .groupby(["_Decade", "_Genre"])
    .size()
    .reset_index(name="Movies")
)

top_genres = (
    genre_trends.groupby("_Genre")["Movies"]
    .sum()
    .nlargest(6)
    .index.tolist()
)

genre_trends = genre_trends[
    genre_trends["_Genre"].isin(top_genres)
].copy()

if not genre_trends.empty:

    genre_trends["Decade"] = (
        genre_trends["_Decade"]
        .astype(int)
        .astype(str)
        + "s"
    )

    fig = px.line(
        genre_trends,
        x="Decade",
        y="Movies",
        color="_Genre",
        markers=True,
        title="Top Genre Records Across Decades",
        color_discrete_sequence=[
            GOLD,
            PURPLE,
            "#65B8A5",
            "#E58D8D",
            "#82A7DB",
            "#D9C66B",
        ],
    )

    fig.update_traces(
        line=dict(width=3),
        marker=dict(size=8),
    )

    fig.update_layout(
        legend_title_text="Primary genre",
    )

    st.plotly_chart(
        style_chart(fig, 450),
        use_container_width=True,
        config={"displaylogo": False},
    )

else:

    st.info(
        "Genre trend information is unavailable."
    )


# ============================================================
# 16. AUDIENCE RATING TRENDS
# ============================================================

heading(
    "04",
    "Audience Rating Trends",
    "Understand how average movie ratings vary across decades.",
)

rating_trends = (
    filtered.dropna(
        subset=["_Rating"]
    )
    .groupby("_Decade")["_Rating"]
    .agg(["mean", "count"])
    .reset_index()
)

if not rating_trends.empty:

    rating_trends["Decade"] = (
        rating_trends["_Decade"]
        .astype(int)
        .astype(str)
        + "s"
    )

    fig = px.line(
        rating_trends,
        x="Decade",
        y="mean",
        markers=True,
        title="Average Audience Rating by Decade",
        color_discrete_sequence=[GOLD],
    )

    fig.update_traces(
        line=dict(width=3),
        marker=dict(
            size=10,
            color=GOLD_LIGHT,
        ),
        hovertemplate=(
            "Decade: %{x}<br>"
            "Average rating: %{y:.2f}/10"
            "<extra></extra>"
        ),
    )

    fig.update_yaxes(
        title="Average rating",
        range=[0, 10],
    )

    st.plotly_chart(
        style_chart(fig, 410),
        use_container_width=True,
        config={"displaylogo": False},
    )

else:

    st.info(
        "No rating data is available."
    )


# ============================================================
# 17. MOVIE DURATION ANALYSIS
# ============================================================

heading(
    "05",
    "Movie Duration Analysis",
    "Explore average movie running time across different decades.",
)

duration_data = (
    filtered.dropna(
        subset=["_Duration", "_Decade"]
    )
    .groupby("_Decade")["_Duration"]
    .mean()
    .reset_index(name="Average Duration")
)

if not duration_data.empty:

    duration_data["Decade"] = (
        duration_data["_Decade"]
        .astype(int)
        .astype(str)
        + "s"
    )

    fig = px.bar(
        duration_data,
        x="Decade",
        y="Average Duration",
        title="Average Movie Duration by Decade",
        color_discrete_sequence=[PURPLE],
    )

    fig.update_traces(
        hovertemplate=(
            "Decade: %{x}<br>"
            "Average duration: %{y:.1f} minutes"
            "<extra></extra>"
        ),
    )

    fig.update_yaxes(
        title="Duration in minutes"
    )

    st.plotly_chart(
        style_chart(fig, 410),
        use_container_width=True,
        config={"displaylogo": False},
    )

else:

    st.info(
        "Movie duration data is unavailable."
    )


# ============================================================
# 18. TREND DATA EXPLORER
# ============================================================

heading(
    "06",
    "Trend Data Explorer",
    "Inspect the yearly production figures behind the charts.",
)

yearly_display = yearly.rename(
    columns={
        "_Year": "Release Year",
        "Movies": "Movie Records",
    }
)

st.dataframe(
    yearly_display,
    use_container_width=True,
    hide_index=True,
)

st.download_button(
    label="Download yearly trend data",
    data=yearly_display.to_csv(
        index=False
    ).encode("utf-8"),
    file_name="bharatcinema_yearly_trends.csv",
    mime="text/csv",
    use_container_width=False,
)


# ============================================================
# 19. FOOTER
# ============================================================

st.html("""
<hr style="border-color:rgba(217,174,105,.30);margin-top:42px;">

<div class="footer">
    <strong style="color:#E8C58B;">
        BHARATCINEMA DNA
    </strong>
    <br>
    CINEMA TRENDS INTELLIGENCE
    <br>
    PYTHON · PANDAS · PLOTLY · SQLITE · STREAMLIT
</div>
""")
