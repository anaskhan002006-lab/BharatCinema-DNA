import sqlite3
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st

# Requires Streamlit 1.33+ for st.html(). Update with: pip install -U streamlit

# ============================================================
# PAGE CONFIGURATION
# ============================================================
st.set_page_config(
    page_title="Cinema DNA Explorer | BharatCinema DNA",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="expanded",
)

BASE_DIR = Path(__file__).resolve().parent.parent
DB_PATH = BASE_DIR / "database" / "bharatcinema.db"
CSV_PATH = BASE_DIR / "data" / "processed" / "indian_movies_cleaned.csv"

BG = "#090B10"
PANEL = "#151A24"
GOLD = "#D9AE69"
GOLD_LIGHT = "#E8C58B"
TEXT = "#F4F0E8"
MUTED = "#AAB3C2"
PURPLE = "#B68ACB"
GRID = "rgba(174, 184, 200, 0.16)"


# ============================================================
# DESIGN
# ============================================================
st.markdown(
    f"""
    <style>
    @import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Playfair+Display:wght@600;700&display=swap');
    .stApp {{
        background: radial-gradient(circle at 12% 0%, rgba(217,174,105,.08), transparent 28%),
                    linear-gradient(145deg,#090B10 0%,#0D1119 55%,#090B10 100%);
        color:{TEXT}; font-family:'DM Sans',sans-serif;
    }}
    [data-testid="stHeader"] {{background:rgba(9,11,16,.88);}}
    .block-container {{max-width:1500px;padding-top:2rem;padding-bottom:3rem;}}
    section[data-testid="stSidebar"] {{background:#0D1119;border-right:1px solid rgba(217,174,105,.18);}}
    section[data-testid="stSidebar"] * {{color:{TEXT};}}
    .hero {{
        padding:40px 44px;border-radius:20px;
        background:radial-gradient(circle at 88% 15%,rgba(217,174,105,.16),transparent 27%),
                   linear-gradient(120deg,#171923 0%,#211E27 55%,#171923 100%);
        border:1px solid rgba(217,174,105,.38);margin:8px 0 26px;
        box-shadow:0 18px 50px rgba(0,0,0,.22);
    }}
    .eyebrow {{color:{GOLD};font-size:11px;letter-spacing:3px;font-weight:700;}}
    .hero h1 {{font-family:'Playfair Display',Georgia,serif;color:#FFF8EA;
        font-size:clamp(32px,4vw,48px);line-height:1.15;margin:14px 0 10px;}}
    .hero p {{color:#C1C7D1;font-size:15px;line-height:1.7;max-width:850px;margin:0;}}
    .section-heading {{color:{GOLD_LIGHT};font-size:22px;font-weight:700;margin:32px 0 5px;}}
    .section-kicker {{color:{MUTED};font-size:13px;margin-bottom:14px;}}
    .metric-card {{background:linear-gradient(145deg,{PANEL},#111722);
        border:1px solid rgba(174,184,200,.18);border-top:2px solid rgba(217,174,105,.72);
        border-radius:14px;padding:17px 19px;min-height:105px;}}
    .metric-label {{color:{MUTED};font-size:10px;letter-spacing:1.4px;font-weight:700;}}
    .metric-value {{color:{GOLD_LIGHT};font-size:27px;font-weight:700;margin-top:9px;}}
    .stTextInput input,.stSelectbox div[data-baseweb="select"],
    .stMultiSelect div[data-baseweb="select"],.stNumberInput input {{
        background:#151A24!important;color:{TEXT}!important;border-color:#394354!important;
    }}
    div[data-testid="stDataFrame"] {{border:1px solid rgba(174,184,200,.18);border-radius:12px;}}
    .note {{color:#98A2B2;font-size:12px;}}
    .footer {{text-align:center;color:#8993A4;padding:25px 10px 8px;font-size:10px;letter-spacing:1.3px;}}

    /* --------------------------------------------------------
       ACCESSIBILITY AND CONTROL CONTRAST FIXES
       -------------------------------------------------------- */
    .section-heading {{color:#E8C58B !important;}}
    .section-kicker {{color:#B8C1CF !important;}}

    /* Search labels, inputs and placeholder text */
    div[data-testid="stTextInput"] label,
    div[data-testid="stTextInput"] label p {{
        color:#E8C58B !important;
        font-weight:600 !important;
    }}
    div[data-testid="stTextInput"] input {{
        background-color:#151A24 !important;
        color:#FFFFFF !important;
        border:1px solid #D9AE69 !important;
        -webkit-text-fill-color:#FFFFFF !important;
    }}
    div[data-testid="stTextInput"] input::placeholder {{
        color:#AAB3C2 !important;
        opacity:1 !important;
        -webkit-text-fill-color:#AAB3C2 !important;
    }}

    /* Primary and download buttons, including their inner text */
    div[data-testid="stButton"] > button,
    div[data-testid="stDownloadButton"] > button,
    section[data-testid="stSidebar"] div[data-testid="stButton"] > button {{
        background:linear-gradient(135deg,#D9AE69,#E8C58B) !important;
        color:#111111 !important;
        border:1px solid #D9AE69 !important;
        border-radius:9px !important;
        font-weight:700 !important;
        opacity:1 !important;
    }}
    div[data-testid="stButton"] > button *,
    div[data-testid="stDownloadButton"] > button *,
    section[data-testid="stSidebar"] div[data-testid="stButton"] > button * {{
        color:#111111 !important;
        -webkit-text-fill-color:#111111 !important;
        opacity:1 !important;
    }}
    div[data-testid="stButton"] > button:hover,
    div[data-testid="stDownloadButton"] > button:hover {{
        background:#F0D5A5 !important;
        border-color:#F0D5A5 !important;
    }}

    /* Keep captions and data labels readable on the dark canvas */
    [data-testid="stCaptionContainer"],
    [data-testid="stCaptionContainer"] p {{color:#B8C1CF !important;}}
    </style>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# DATA LOADING
# ============================================================
@st.cache_data(show_spinner="Loading Indian cinema records...")
def load_movies(db_path: str, csv_path: str, db_mtime: float, csv_mtime: float) -> pd.DataFrame:
    del db_mtime, csv_mtime
    db_file, csv_file = Path(db_path), Path(csv_path)

    if db_file.exists():
        try:
            with sqlite3.connect(db_file) as conn:
                tables = pd.read_sql_query(
                    "SELECT name FROM sqlite_master WHERE type='table' AND name='movies'", conn
                )
                if not tables.empty:
                    result = pd.read_sql_query("SELECT * FROM movies", conn)
                    if not result.empty:
                        return result
        except (sqlite3.Error, pd.errors.DatabaseError):
            pass

    if csv_file.exists():
        try:
            return pd.read_csv(csv_file)
        except (OSError, pd.errors.ParserError, UnicodeDecodeError) as exc:
            st.error(f"Could not read the cleaned CSV dataset: {exc}")
            return pd.DataFrame()

    return pd.DataFrame()


def find_col(frame: pd.DataFrame, *names: str):
    lookup = {str(col).strip().lower(): col for col in frame.columns}
    for name in names:
        if name.lower() in lookup:
            return lookup[name.lower()]
    return None


def chart_style(fig, height=410):
    fig.update_layout(
        template="plotly_dark",
        paper_bgcolor="rgba(0,0,0,0)",
        plot_bgcolor="rgba(0,0,0,0)",
        font=dict(family="DM Sans, Arial", size=13, color=TEXT),
        title=dict(x=.02, xanchor="left", font=dict(size=18, color="#F5EAD7")),
        height=height,
        margin=dict(l=25, r=25, t=65, b=45),
        hoverlabel=dict(bgcolor="#202938", bordercolor=GOLD, font=dict(color=TEXT)),
        legend=dict(bgcolor="rgba(0,0,0,0)"),
    )
    fig.update_xaxes(showgrid=True, gridcolor=GRID, zeroline=False, automargin=True)
    fig.update_yaxes(showgrid=True, gridcolor=GRID, zeroline=False, automargin=True)
    return fig


def section(number, title, subtitle):
    st.markdown(f'<div class="section-heading">{number} / {title}</div>', unsafe_allow_html=True)
    st.markdown(f'<div class="section-kicker">{subtitle}</div>', unsafe_allow_html=True)


def metric(label, value):
    st.markdown(
        f'<div class="metric-card"><div class="metric-label">{label}</div>'
        f'<div class="metric-value">{value}</div></div>',
        unsafe_allow_html=True,
    )


# Use file modification times as cache keys so updated local data is reloaded.
db_mtime = DB_PATH.stat().st_mtime if DB_PATH.exists() else 0.0
csv_mtime = CSV_PATH.stat().st_mtime if CSV_PATH.exists() else 0.0
df = load_movies(str(DB_PATH), str(CSV_PATH), db_mtime, csv_mtime)

if df.empty:
    st.error("No cinema data could be loaded.")
    st.info("Place bharatcinema.db in database/ or indian_movies_cleaned.csv in data/processed/.")
    st.stop()

# Resolve the schema used by the supplied cleaned dataset.
title_col = find_col(df, "Name", "Title", "Movie")
year_col = find_col(df, "Year", "Release_Year")
duration_col = find_col(df, "Duration", "Runtime")
genre_col = find_col(df, "Primary_Genre", "Genre", "Genres")
rating_col = find_col(df, "Rating", "IMDb_Rating")
votes_col = find_col(df, "Votes", "Vote_Count")
director_col = find_col(df, "Director", "Director_Name")
actor_cols = [c for c in [find_col(df, "Actor 1"), find_col(df, "Actor 2"), find_col(df, "Actor 3")] if c]
decade_col = find_col(df, "Decade")

required = [title_col, year_col, genre_col]
if any(col is None for col in required):
    st.error("The dataset must contain movie title, release year and genre columns.")
    st.caption(f"Detected columns: {', '.join(map(str, df.columns))}")
    st.stop()

data = df.copy()
for col in [year_col, duration_col, rating_col, votes_col, decade_col]:
    if col:
        data[col] = pd.to_numeric(data[col], errors="coerce")

data["_Title"] = data[title_col].fillna("").astype(str).str.strip()
data["_Year"] = data[year_col]
data["_Genre"] = data[genre_col].fillna("").astype(str).str.strip()
data["_Director"] = data[director_col].fillna("").astype(str).str.strip() if director_col else ""
data["_Decade"] = data[decade_col] if decade_col else (data["_Year"] // 10) * 10
data["_Rating"] = data[rating_col] if rating_col else pd.NA
data["_Votes"] = data[votes_col] if votes_col else pd.NA
data["_Duration"] = data[duration_col] if duration_col else pd.NA

# Exclude empty titles; keep missing years/ratings visible in the data explorer.
data = data[data["_Title"].ne("")].copy()
if year_col:
    data = data[data["_Year"].isna() | data["_Year"].between(1900, 2030)].copy()


# ============================================================
# FILTERS
# ============================================================
st.sidebar.markdown("## 🎞️ CINEMA FILTERS")
st.sidebar.caption("Build a focused view of the Indian cinema dataset.")

filtered = data.copy()
valid_years = data["_Year"].dropna()
if not valid_years.empty:
    min_year, max_year = int(valid_years.min()), int(valid_years.max())
    if min_year < max_year:
        year_range = st.sidebar.slider(
            "Release year",
            min_value=min_year,
            max_value=max_year,
            value=(min_year, max_year),
        )
        filtered = filtered[filtered["_Year"].between(*year_range) | filtered["_Year"].isna()]

genres = sorted(g for g in filtered["_Genre"].dropna().unique() if g)
selected_genres = st.sidebar.multiselect("Primary genre", genres, default=[])
if selected_genres:
    filtered = filtered[filtered["_Genre"].isin(selected_genres)]

if director_col:
    directors = sorted(d for d in filtered["_Director"].unique() if d)
    selected_directors = st.sidebar.multiselect(
        "Director", directors, default=[], help="Select one or more directors."
    )
    if selected_directors:
        filtered = filtered[filtered["_Director"].isin(selected_directors)]

if rating_col and filtered["_Rating"].notna().any():
    min_rating = float(filtered["_Rating"].min())
    max_rating = float(filtered["_Rating"].max())
    if min_rating < max_rating:
        rating_floor = st.sidebar.slider(
            "Minimum rating", min_value=0.0, max_value=10.0,
            value=0.0, step=0.5,
        )
        filtered = filtered[filtered["_Rating"].isna() | (filtered["_Rating"] >= rating_floor)]

st.sidebar.markdown("---")
st.sidebar.caption(f"Dataset records: {len(data):,}")
st.sidebar.caption(f"Filtered records: {len(filtered):,}")
if st.sidebar.button("Reset all filters", use_container_width=True):
    st.rerun()


# ============================================================
# HERO AND SUMMARY
# ============================================================
st.html("""
<div class="hero">
  <div class="eyebrow">BHARATCINEMA DNA / INTELLIGENCE MODULE 01</div>
  <h1>Explore the DNA of Indian Cinema.</h1>
  <p>Search films, compare genres and decades, examine audience ratings, and discover directors represented in the cleaned Indian movie dataset.</p>
</div>
""")

if filtered.empty:
    st.warning("No movies match the selected filters. Adjust the filters in the sidebar.")
    st.stop()

rated = filtered["_Rating"].dropna()
director_count = filtered.loc[filtered["_Director"].ne(""), "_Director"].nunique()
decade_count = filtered["_Decade"].dropna().nunique()
average_rating = rated.mean() if not rated.empty else None

k1, k2, k3, k4 = st.columns(4)
with k1: metric("MOVIES IN VIEW", f"{len(filtered):,}")
with k2: metric("AVERAGE RATING", f"{average_rating:.2f}/10" if average_rating is not None else "N/A")
with k3: metric("DIRECTORS", f"{director_count:,}" if director_col else "N/A")
with k4: metric("DECADES REPRESENTED", f"{decade_count:,}")


# ============================================================
# DECADE ANALYSIS
# ============================================================
section("01", "Cinema Through Decades", "Explore how the number of movie records is distributed over time.")
decade_data = (
    filtered.dropna(subset=["_Decade"])
    .groupby("_Decade").size().reset_index(name="Movies")
    .sort_values("_Decade")
)
if not decade_data.empty:
    decade_data["Decade"] = decade_data["_Decade"].astype(int).astype(str) + "s"
    fig = px.bar(decade_data, x="Decade", y="Movies", text="Movies",
                 title="Movie Records by Release Decade",
                 color_discrete_sequence=[GOLD])
    fig.update_traces(texttemplate="%{text:,}", textposition="outside",
                      hovertemplate="<b>%{x}</b><br>Records: %{y:,}<extra></extra>")
    fig.update_yaxes(rangemode="tozero", tickformat=",")
    st.plotly_chart(chart_style(fig, 390), use_container_width=True,
                    config={"displaylogo": False, "responsive": True})
else:
    st.info("Decade analysis is unavailable because release-year data is missing.")


# ============================================================
# GENRE AND RATING ANALYSIS
# ============================================================
left, right = st.columns(2, gap="large")
with left:
    section("02", "Genre Intelligence", "Most frequently represented primary genres.")
    genre_data = filtered["_Genre"].replace("", pd.NA).dropna().value_counts().head(12).sort_values()
    if not genre_data.empty:
        gdf = genre_data.rename_axis("Genre").reset_index(name="Movies")
        fig = px.bar(gdf, x="Movies", y="Genre", orientation="h", text="Movies",
                     title="Most Common Primary Genres", color_discrete_sequence=[PURPLE])
        fig.update_traces(textposition="outside", cliponaxis=False,
                          hovertemplate="<b>%{y}</b><br>Records: %{x:,}<extra></extra>")
        st.plotly_chart(chart_style(fig, max(360, 30 * len(gdf) + 130)),
                        use_container_width=True, config={"displaylogo": False})
    else:
        st.info("No genre values are available in this selection.")

with right:
    section("03", "Audience Rating Distribution", "Distribution of available ratings; unrated records are excluded.")
    rating_values = filtered["_Rating"].dropna()
    if not rating_values.empty:
        fig = px.histogram(rating_values.to_frame("Rating"), x="Rating", nbins=20,
                           title="Movie Rating Distribution",
                           color_discrete_sequence=[GOLD])
        fig.update_traces(hovertemplate="Rating range: %{x}<br>Movies: %{y:,}<extra></extra>")
        fig.update_xaxes(title="Rating (out of 10)", range=[0, 10])
        fig.update_yaxes(title="Number of movies")
        st.plotly_chart(chart_style(fig, 390), use_container_width=True,
                        config={"displaylogo": False})
    else:
        st.info("No rating values are available in this selection.")


# ============================================================
# RATING BY DECADE AND TOP DIRECTORS
# ============================================================
left, right = st.columns(2, gap="large")
with left:
    section("04", "Rating Across Decades", "Average rating for records with both a year/decade and rating.")
    rating_decade = filtered.dropna(subset=["_Rating", "_Decade"])
    if not rating_decade.empty:
        trend = rating_decade.groupby("_Decade")["_Rating"].agg(["mean", "count"]).reset_index()
        trend["Decade"] = trend["_Decade"].astype(int).astype(str) + "s"
        fig = px.line(trend, x="Decade", y="mean", markers=True,
                      title="Average Rating by Decade", custom_data=["count"])
        fig.update_traces(line=dict(color=GOLD, width=3),
                          marker=dict(size=9, color=GOLD_LIGHT),
                          hovertemplate="<b>%{x}</b><br>Average: %{y:.2f}/10<br>Rated records: %{customdata[0]:,}<extra></extra>")
        fig.update_yaxes(title="Average rating", range=[0, 10])
        st.plotly_chart(chart_style(fig, 390), use_container_width=True,
                        config={"displaylogo": False})
    else:
        st.info("Not enough rating and decade data for this chart.")

with right:
    section("05", "Director Intelligence", "Directors with the most records in the current selection.")
    if director_col:
        top_directors = filtered["_Director"].replace("", pd.NA).dropna().value_counts().head(10)
        if not top_directors.empty:
            ddf = top_directors.rename_axis("Director").reset_index(name="Movies")
            fig = px.bar(ddf.sort_values("Movies"), x="Movies", y="Director",
                         orientation="h", title="Top Directors by Movie Records",
                         color_discrete_sequence=[PURPLE])
            fig.update_traces(hovertemplate="<b>%{y}</b><br>Records: %{x:,}<extra></extra>")
            st.plotly_chart(chart_style(fig, max(390, 30 * len(ddf) + 120)),
                            use_container_width=True, config={"displaylogo": False})
        else:
            st.info("No director records in this selection.")
    else:
        st.info("Director information is not available in the dataset.")


# ============================================================
# SEARCH AND MOVIE TABLE
# ============================================================
section("06", "Movie Discovery", "Search titles, cast members or directors and inspect matching records.")
search = st.text_input("Search the cinema database", placeholder="Try a movie title, actor or director...")
searchable_cols = [title_col, director_col, *actor_cols]
searchable_cols = list(dict.fromkeys(c for c in searchable_cols if c))
results = filtered.copy()
if search.strip():
    mask = pd.Series(False, index=results.index)
    for col in searchable_cols:
        mask |= results[col].fillna("").astype(str).str.contains(search.strip(), case=False, regex=False)
    results = results[mask]

st.caption(f"{len(results):,} matching movie record(s).")
display_cols = [title_col, year_col, genre_col, rating_col, votes_col, director_col, *actor_cols, duration_col]
display_cols = list(dict.fromkeys(c for c in display_cols if c and c in results.columns))
if results.empty:
    st.info("No matching records. Try another search term or adjust the sidebar filters.")
else:
    st.dataframe(
        results[display_cols].sort_values(by=year_col, ascending=False, na_position="last")
        .head(250),
        use_container_width=True,
        hide_index=True,
        column_config={
            year_col: st.column_config.NumberColumn("Year", format="%d"),
            rating_col: st.column_config.NumberColumn("Rating", format="%.1f / 10"),
            votes_col: st.column_config.NumberColumn("Votes", format="%d"),
            duration_col: st.column_config.NumberColumn("Duration (min)", format="%d"),
        },
    )
    st.download_button(
        "Download filtered results as CSV",
        data=results[display_cols].to_csv(index=False).encode("utf-8"),
        file_name="bharatcinema_filtered_movies.csv",
        mime="text/csv",
    )

st.html("""
<hr style="border-color:rgba(217,174,105,.22);margin-top:42px;">
<div class="footer">
  <strong style="color:#D9AE69;">BHARATCINEMA DNA</strong><br>
  INDIAN CINEMA INTELLIGENCE · PYTHON · PANDAS · PLOTLY · SQLITE
</div>
""")
