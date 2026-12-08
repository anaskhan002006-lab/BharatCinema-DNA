
import sqlite3
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st


# ============================================================
# 1. CONFIGURATION
# ============================================================

st.set_page_config(
    page_title="Director Analyzer | BharatCinema DNA",
    page_icon="🎥",
    layout="wide",
)

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "database" / "bharatcinema.db"
CSV_PATH = BASE_DIR / "data" / "processed" / "indian_movies_cleaned.csv"

GOLD = "#D9AE69"
LIGHT_GOLD = "#E8C58B"
WHITE = "#F4F0E8"
MUTED = "#C5CEDB"
PURPLE = "#B68ACB"


# ============================================================
# 2. DESIGN
# ============================================================

st.markdown(
    f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@600;700&display=swap');

    .stApp {{
        background:
            radial-gradient(circle at 12% 0%, rgba(217,174,105,.08), transparent 28%),
            linear-gradient(145deg,#090B10,#0D1119 55%,#090B10);
        color:{WHITE};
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
        color:{WHITE};
    }}

    .hero {{
        padding:42px;
        border-radius:20px;
        background:
            radial-gradient(circle at 88% 15%,rgba(217,174,105,.16),transparent 27%),
            linear-gradient(120deg,#171923,#211E27 55%,#171923);
        border:1px solid rgba(217,174,105,.38);
        margin-bottom:28px;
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
    }}

    .hero p {{
        color:#E0E4EB;
        font-size:15px;
        line-height:1.8;
        max-width:850px;
    }}

    .section-heading {{
        color:{LIGHT_GOLD} !important;
        font-size:22px;
        font-weight:700;
        margin:30px 0 5px;
    }}

    .section-subtitle {{
        color:{MUTED} !important;
        font-size:13px;
        margin-bottom:15px;
    }}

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
        color:{LIGHT_GOLD};
        font-size:26px;
        font-weight:700;
        margin-top:10px;
    }}

    div[data-testid="stSelectbox"] label,
    div[data-testid="stTextInput"] label {{
        color:{LIGHT_GOLD} !important;
        font-weight:600 !important;
    }}

    div[data-testid="stTextInput"] input {{
        background:#151A24 !important;
        color:#FFFFFF !important;
        border:1px solid {GOLD} !important;
        -webkit-text-fill-color:#FFFFFF !important;
    }}

    div[data-testid="stTextInput"] input::placeholder {{
        color:#C5CEDB !important;
        opacity:1 !important;
    }}

    div[data-testid="stDownloadButton"] button {{
        background:linear-gradient(135deg,#D9AE69,#E8C58B) !important;
        color:#111111 !important;
        border:1px solid #D9AE69 !important;
        border-radius:9px !important;
        font-weight:700 !important;
    }}

    div[data-testid="stDownloadButton"] button * {{
        color:#111111 !important;
        -webkit-text-fill-color:#111111 !important;
    }}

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

@st.cache_data(show_spinner="Loading director intelligence...")
def load_data(db_path, csv_path, db_mtime, csv_mtime):

    del db_mtime, csv_mtime

    database = Path(db_path)
    csv_file = Path(csv_path)

    if database.exists():
        try:
            with sqlite3.connect(database) as conn:

                tables = pd.read_sql_query(
                    """
                    SELECT name FROM sqlite_master
                    WHERE type='table' AND name='movies'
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

    if csv_file.exists():
        try:
            return pd.read_csv(csv_file)
        except Exception as error:
            st.error(f"Dataset loading error: {error}")
            return pd.DataFrame()

    return pd.DataFrame()


def find_column(df, *names):

    lookup = {
        str(col).strip().lower(): col
        for col in df.columns
    }

    for name in names:
        if name.lower() in lookup:
            return lookup[name.lower()]

    return None


def heading(number, title, subtitle):

    st.markdown(
        f'<div class="section-heading">{number} / {title}</div>',
        unsafe_allow_html=True,
    )

    st.markdown(
        f'<div class="section-subtitle">{subtitle}</div>',
        unsafe_allow_html=True,
    )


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
# 4. CHART STYLING
# ============================================================

def style_chart(fig, height=400):

    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="#0D1119",
        plot_bgcolor="#0D1119",

        font=dict(
            family="DM Sans, Arial",
            size=14,
            color=WHITE,
        ),

        title=dict(
            font=dict(size=20, color=LIGHT_GOLD),
            x=0.02,
        ),

        height=height,
        margin=dict(l=45, r=35, t=70, b=55),

        hoverlabel=dict(
            bgcolor="#202938",
            bordercolor=GOLD,
            font=dict(color="#FFFFFF", size=14),
        ),

        legend=dict(
            font=dict(color=WHITE, size=13),
            bgcolor="rgba(21,26,36,0.8)",
        ),
    )

    fig.update_xaxes(
        title_font=dict(color=LIGHT_GOLD, size=14),
        tickfont=dict(color=WHITE, size=12),
        gridcolor="rgba(255,255,255,0.14)",
        zerolinecolor="rgba(255,255,255,0.2)",
    )

    fig.update_yaxes(
        title_font=dict(color=LIGHT_GOLD, size=14),
        tickfont=dict(color=WHITE, size=12),
        gridcolor="rgba(255,255,255,0.14)",
        zerolinecolor="rgba(255,255,255,0.2)",
    )

    return fig


# ============================================================
# 5. LOAD DATASET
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
# 6. DETECT COLUMNS
# ============================================================

title_col = find_column(df, "Name", "Title", "Movie")
year_col = find_column(df, "Year", "Release_Year")
director_col = find_column(df, "Director", "Director_Name")
rating_col = find_column(df, "Rating", "IMDb_Rating")
genre_col = find_column(df, "Primary_Genre", "Genre", "Genres")
duration_col = find_column(df, "Duration", "Runtime")
votes_col = find_column(df, "Votes", "Vote_Count")

if not title_col or not year_col or not director_col:
    st.error("Movie title, year or director column is missing.")
    st.write("Available columns:", list(df.columns))
    st.stop()


# ============================================================
# 7. DATA PREPARATION
# ============================================================

data = df.copy()

for col in [year_col, rating_col, duration_col, votes_col]:
    if col:
        data[col] = pd.to_numeric(data[col], errors="coerce")

data["_Title"] = data[title_col].fillna("").astype(str).str.strip()
data["_Year"] = data[year_col]

data["_Director"] = (
    data[director_col]
    .fillna("")
    .astype(str)
    .str.strip()
)

data["_Rating"] = (
    data[rating_col] if rating_col else pd.NA
)

data["_Genre"] = (
    data[genre_col].fillna("").astype(str).str.strip()
    if genre_col else "Unknown"
)

data["_Duration"] = (
    data[duration_col] if duration_col else pd.NA
)

data["_Votes"] = (
    data[votes_col] if votes_col else pd.NA
)

data = data[
    data["_Title"].ne("")
    & data["_Director"].ne("")
    & data["_Year"].between(1900, 2030)
].copy()

if data.empty:
    st.warning("No valid director records were found.")
    st.stop()


# ============================================================
# 8. HERO
# ============================================================

st.html("""
<div class="hero">
    <div class="eyebrow">
        BHARATCINEMA DNA / INTELLIGENCE MODULE 03
    </div>
    <h1>Discover the Minds Behind Indian Cinema.</h1>
    <p>
        Explore the filmographies, creative output, audience ratings
        and genre patterns of directors represented in the dataset.
    </p>
</div>
""")


# ============================================================
# 9. DIRECTOR SEARCH AND FILTER
# ============================================================

st.sidebar.markdown("## 🎬 DIRECTOR FILTERS")
st.sidebar.caption("Find and analyse directors.")

search_text = st.sidebar.text_input(
    "Search director",
    placeholder="Enter director name...",
)

directors = sorted(data["_Director"].unique())

if search_text.strip():

    directors = [
        director for director in directors
        if search_text.lower() in director.lower()
    ]

if not directors:
    st.warning("No director matches your search.")
    st.stop()

selected_director = st.sidebar.selectbox(
    "Select director",
    directors,
)

# Selected director's records
director_data = data[
    data["_Director"] == selected_director
].copy()

# Optional year range for the selected director
min_year = int(director_data["_Year"].min())
max_year = int(director_data["_Year"].max())

if min_year < max_year:

    year_range = st.sidebar.slider(
        "Film release period",
        min_value=min_year,
        max_value=max_year,
        value=(min_year, max_year),
    )

    director_data = director_data[
        director_data["_Year"].between(*year_range)
    ]


if director_data.empty:
    st.warning("No films match this director and period.")
    st.stop()


# ============================================================
# 10. DIRECTOR OVERVIEW
# ============================================================

heading(
    "01",
    "Director Overview",
    "A snapshot of the selected director's records.",
)

film_count = len(director_data)

average_rating = director_data["_Rating"].mean()

rated_count = director_data["_Rating"].count()

first_year = int(director_data["_Year"].min())
last_year = int(director_data["_Year"].max())

average_duration = director_data["_Duration"].mean()

c1, c2, c3, c4 = st.columns(4)

with c1:
    metric("MOVIE RECORDS", f"{film_count:,}")

with c2:
    metric(
        "AVERAGE RATING",
        f"{average_rating:.2f}/10"
        if pd.notna(average_rating) else "N/A",
    )

with c3:
    metric("FIRST YEAR IN VIEW", str(first_year))

with c4:
    metric(
        "AVERAGE DURATION",
        f"{average_duration:.0f} min"
        if pd.notna(average_duration) else "N/A",
    )

st.caption(
    f"Director: {selected_director} · "
    f"Rated records: {rated_count:,} · "
    f"Year range: {first_year}–{last_year}"
)


# ============================================================
# 11. TOP DIRECTORS
# ============================================================

heading(
    "02",
    "Director Rankings",
    "Directors with the highest number of movie records in the dataset.",
)

top_directors = (
    data["_Director"]
    .value_counts()
    .head(10)
    .sort_values()
)

top_df = (
    top_directors
    .rename_axis("Director")
    .reset_index(name="Movies")
)

fig = px.bar(
    top_df,
    x="Movies",
    y="Director",
    orientation="h",
    title="Top 10 Directors by Movie Records",
    color_discrete_sequence=[GOLD],
)

fig.update_traces(
    hovertemplate=(
        "<b>%{y}</b><br>"
        "Movie records: %{x:,}"
        "<extra></extra>"
    ),
)

st.plotly_chart(
    style_chart(fig, 430),
    use_container_width=True,
)


# ============================================================
# 12. DIRECTOR FILMOGRAPHY
# ============================================================

heading(
    "03",
    "Director Filmography",
    "Explore the movie records associated with the selected director.",
)

filmography = (
    director_data.groupby("_Year")
    .size()
    .reset_index(name="Movies")
    .sort_values("_Year")
)

fig = px.bar(
    filmography,
    x="_Year",
    y="Movies",
    title=f"Yearly Movie Records — {selected_director}",
    color_discrete_sequence=[PURPLE],
)

fig.update_traces(
    hovertemplate=(
        "Year: %{x:.0f}<br>"
        "Movie records: %{y:,}"
        "<extra></extra>"
    ),
)

fig.update_xaxes(title="Release year")
fig.update_yaxes(title="Movie records")

st.plotly_chart(
    style_chart(fig, 400),
    use_container_width=True,
)


# ============================================================
# 13. DIRECTOR GENRE ANALYSIS
# ============================================================

heading(
    "04",
    "Genre Distribution",
    "Explore the genres represented in this director's filmography.",
)

genre_data = (
    director_data["_Genre"]
    .replace("", pd.NA)
    .dropna()
    .value_counts()
    .head(10)
    .reset_index()
)

if not genre_data.empty:

    genre_data.columns = ["Genre", "Movies"]

    fig = px.pie(
        genre_data,
        names="Genre",
        values="Movies",
        hole=0.55,
        title="Director Genre Distribution",
        color_discrete_sequence=[
            GOLD,
            PURPLE,
            "#65B8A5",
            "#E58D8D",
            "#82A7DB",
            "#D9C66B",
            "#9E9E9E",
        ],
    )

    fig.update_traces(
        textposition="inside",
        textinfo="percent+label",
        textfont=dict(color="#FFFFFF", size=12),
        hovertemplate=(
            "<b>%{label}</b><br>"
            "Records: %{value:,}<br>"
            "Share: %{percent}"
            "<extra></extra>"
        ),
    )

    st.plotly_chart(
        style_chart(fig, 450),
        use_container_width=True,
    )

else:
    st.info("No genre information is available.")


# ============================================================
# 14. DIRECTOR RATING ANALYSIS
# ============================================================

heading(
    "05",
    "Audience Rating Analysis",
    "Compare the ratings of the selected director's movie records.",
)

rating_data = director_data.dropna(
    subset=["_Rating"]
)

if not rating_data.empty:

    fig = px.histogram(
        rating_data,
        x="_Rating",
        nbins=15,
        title="Rating Distribution of Director's Films",
        color_discrete_sequence=[GOLD],
    )

    fig.update_xaxes(
        title="Rating out of 10",
        range=[0, 10],
    )

    fig.update_yaxes(
        title="Number of movie records",
    )

    st.plotly_chart(
        style_chart(fig, 400),
        use_container_width=True,
    )

else:
    st.info("No ratings are available for this director.")


# ============================================================
# 15. MOVIE RECORDS
# ============================================================

heading(
    "06",
    "Director's Movie Records",
    "Inspect the available titles, years, ratings and genres.",
)

display_columns = [
    title_col,
    year_col,
    director_col,
    genre_col,
    rating_col,
    duration_col,
    votes_col,
]

display_columns = list(
    dict.fromkeys(
        col for col in display_columns
        if col and col in director_data.columns
    )
)

movie_table = (
    director_data[display_columns]
    .sort_values(
        by=year_col,
        ascending=False,
        na_position="last",
    )
)

st.dataframe(
    movie_table,
    use_container_width=True,
    hide_index=True,
)

st.download_button(
    label="Download director filmography",
    data=movie_table.to_csv(index=False).encode("utf-8"),
    file_name="director_filmography.csv",
    mime="text/csv",
)


# ============================================================
# 16. FOOTER
# ============================================================

st.html("""
<hr style="border-color:rgba(217,174,105,.30);margin-top:42px;">

<div class="footer">
    <strong style="color:#E8C58B;">BHARATCINEMA DNA</strong>
    <br>
    DIRECTOR INTELLIGENCE
    <br>
    PYTHON · PANDAS · PLOTLY · SQLITE · STREAMLIT
</div>
""")
