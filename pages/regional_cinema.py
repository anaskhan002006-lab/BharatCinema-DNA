
from pathlib import Path

import pandas as pd
import plotly.express as px
import streamlit as st


# ============================================================
# CONFIGURATION
# ============================================================

ROOT = Path(__file__).resolve().parents[1]

MOVIES_FILE = ROOT / "data" / "processed" / "indian_movies_cleaned.csv"
VERIFIED_FILE = ROOT / "data" / "processed" / "wikidata_v5_verified.csv"

GOLD = "#D4AF65"
LIGHT_GOLD = "#F0D9A5"
DARK_GOLD = "#A9823E"
BACKGROUND = "#101116"
CARD = "#191A20"
TEXT = "#F2F0EA"
MUTED = "#AAA9A4"


# ============================================================
# PREMIUM BLACK AND GOLD THEME
# ============================================================

st.markdown("""
<style>

/* MAIN APPLICATION */

.stApp,
[data-testid="stAppViewContainer"] {
    background: #101116 !important;
    color: #F2F0EA !important;
}

[data-testid="stHeader"] {
    background: #101116 !important;
}

[data-testid="stToolbar"] {
    background: transparent !important;
}

.main .block-container {
    max-width: 1450px;
    padding-top: 2.2rem;
    padding-bottom: 3rem;
}

/* SIDEBAR */

[data-testid="stSidebar"] {
    background: #15161C !important;
    border-right: 1px solid rgba(212,175,101,0.3);
}

[data-testid="stSidebar"] * {
    color: #F2F0EA;
}

[data-testid="stSidebar"] h1,
[data-testid="stSidebar"] h2,
[data-testid="stSidebar"] h3 {
    color: #F0D9A5 !important;
}

[data-testid="stSidebar"] label {
    color: #E4DFD3 !important;
}

[data-testid="stSidebar"] hr {
    border-color: rgba(212,175,101,0.3) !important;
}

/* HERO */

.regional-hero {
    background:
        radial-gradient(
            circle at 5% 10%,
            rgba(184,139,59,0.20),
            transparent 42%
        ),
        linear-gradient(
            120deg,
            #211D16 0%,
            #171923 65%,
            #101116 100%
        );
    padding: 48px 45px;
    border-radius: 22px;
    border: 1px solid rgba(212,175,101,0.38);
    margin-bottom: 30px;
    box-shadow: 0 12px 35px rgba(0,0,0,0.28);
}

.regional-eyebrow {
    color: #D4AF65;
    font-size: 11px;
    font-weight: 800;
    letter-spacing: 4px;
    margin-bottom: 20px;
}

.regional-title {
    color: #F0D9A5;
    font-family: Georgia, serif;
    font-size: 43px;
    font-weight: 700;
    line-height: 1.2;
    margin: 0 0 17px 0;
}

.regional-subtitle {
    color: #D4D3D0;
    font-size: 15px;
    line-height: 1.8;
    margin: 0;
    max-width: 900px;
}

/* SECTION HEADINGS */

.section-heading {
    color: #F0D9A5;
    font-size: 24px;
    font-weight: 800;
    margin-top: 25px;
    margin-bottom: 7px;
}

.section-description {
    color: #AAA9A4;
    font-size: 13px;
    margin-bottom: 20px;
}

/* KPI CARDS */

[data-testid="stMetric"] {
    background: linear-gradient(145deg,#202127,#17181E) !important;
    border: 1px solid rgba(212,175,101,0.35) !important;
    border-radius: 15px !important;
    padding: 20px 18px !important;
    min-height: 115px;
    box-shadow: 0 7px 18px rgba(0,0,0,0.2);
}

[data-testid="stMetricLabel"] {
    color: #C8C2B5 !important;
}

[data-testid="stMetricValue"] {
    color: #F0D9A5 !important;
    font-size: 32px !important;
    font-weight: 700 !important;
}

/* CUSTOM METADATA NOTICE */

.metadata-notice {
    background: linear-gradient(110deg,#211D16,#191A20);
    border: 1px solid #A9823E;
    border-radius: 12px;
    padding: 17px 20px;
    color: #F0D9A5;
    font-size: 14px;
    line-height: 1.7;
    margin-bottom: 20px;
}

/* OTHER ALERTS */

[data-testid="stAlert"] {
    background: #211F1A !important;
    border: 1px solid #A9823E !important;
    border-radius: 12px !important;
}

[data-testid="stAlert"] p {
    color: #F0D9A5 !important;
}

/* TEXT INPUT */

.stTextInput input,
.stNumberInput input {
    background: #202127 !important;
    color: #F2F0EA !important;
    border: 1px solid rgba(212,175,101,0.4) !important;
    border-radius: 9px !important;
}

.stTextInput input::placeholder {
    color: #AAA9A4 !important;
}

/* MULTISELECT CONTAINER */

[data-testid="stMultiSelect"] {
    background: transparent !important;
}

[data-testid="stMultiSelect"] [data-baseweb="select"] > div {
    background: #202127 !important;
    border: 1px solid #A9823E !important;
    border-radius: 10px !important;
    color: #F0D9A5 !important;
    box-shadow: none !important;
}

/* MULTISELECT SELECTED TAGS */

[data-testid="stMultiSelect"] [data-baseweb="tag"] {
    background: #594522 !important;
    border: 1px solid #D4AF65 !important;
    border-radius: 7px !important;
    color: #F0D9A5 !important;
}

[data-testid="stMultiSelect"] [data-baseweb="tag"] span {
    color: #F0D9A5 !important;
}

[data-testid="stMultiSelect"] [data-baseweb="tag"] svg {
    fill: #F0D9A5 !important;
    color: #F0D9A5 !important;
}

[data-testid="stMultiSelect"] input {
    color: #F0D9A5 !important;
    caret-color: #D4AF65 !important;
}

/* MULTISELECT DROPDOWN */

[data-baseweb="popover"] {
    background: #202127 !important;
    border: 1px solid #A9823E !important;
}

[data-baseweb="menu"] {
    background: #202127 !important;
}

[data-baseweb="menu"] * {
    color: #F2F0EA !important;
}

[data-baseweb="option"] {
    background: #202127 !important;
    color: #F2F0EA !important;
}

[data-baseweb="option"]:hover {
    background: #594522 !important;
}

/* SLIDER */

[data-testid="stSlider"] [role="slider"] {
    background: #D4AF65 !important;
    border-color: #F0D9A5 !important;
}

[data-testid="stSlider"] [data-testid="stTickBar"] {
    background: #A9823E !important;
}

/* GENERAL TEXT */

.stMarkdown p,
.stMarkdown li {
    color: #D8D6D0;
}

h1, h2, h3, h4 {
    color: #F0D9A5;
}

/* DIVIDERS */

hr {
    border-color: rgba(212,175,101,0.27) !important;
}

/* DATA TABLE */

[data-testid="stDataFrame"] {
    border: 1px solid rgba(212,175,101,0.3);
    border-radius: 12px;
    overflow: hidden;
}

/* DOWNLOAD BUTTON */

.stDownloadButton button {
    background: linear-gradient(110deg,#A9823E,#D4AF65) !important;
    color: #171717 !important;
    border: none !important;
    border-radius: 9px !important;
    padding: 10px 20px !important;
    font-weight: 800 !important;
}

.stDownloadButton button:hover {
    background: #F0D9A5 !important;
    color: #111111 !important;
}

/* FOOTER */

.data-footer {
    background: #191A20;
    border: 1px solid rgba(212,175,101,0.3);
    border-radius: 12px;
    padding: 20px;
    margin-top: 15px;
}

.data-footer-title {
    color: #D4AF65;
    font-size: 13px;
    font-weight: 800;
    letter-spacing: 2px;
    margin-bottom: 10px;
}

.data-footer-text {
    color: #C8C6BF;
    font-size: 13px;
    line-height: 1.8;
}

</style>
""", unsafe_allow_html=True)


# ============================================================
# DATA LOADING
# ============================================================

@st.cache_data
def load_csv(path):
    if not path.exists():
        return pd.DataFrame()

    for encoding in ("utf-8", "utf-8-sig", "latin-1"):
        try:
            return pd.read_csv(path, encoding=encoding)
        except UnicodeDecodeError:
            continue

    return pd.read_csv(path)


def normalize_name(series):
    return (
        series.fillna("")
        .astype(str)
        .str.strip()
        .str.lower()
        .str.replace(r"[^a-z0-9]+", "", regex=True)
    )


def prepare_year(series):
    return pd.to_numeric(series, errors="coerce").round()


@st.cache_data
def load_regional_data():
    movies = load_csv(MOVIES_FILE)
    verified = load_csv(VERIFIED_FILE)

    if movies.empty:
        return pd.DataFrame(), pd.DataFrame()

    expected_columns = [
        "Name",
        "Year",
        "Genre",
        "Rating",
        "Votes",
        "Director",
        "Primary_Genre",
    ]

    for column in expected_columns:
        if column not in movies.columns:
            movies[column] = None

    movies["Year"] = prepare_year(movies["Year"])

    if verified.empty or "Name" not in verified.columns:
        movies["Language"] = "Unknown"
        movies["Country"] = "Unknown"
        movies["Wikidata_ID"] = None
        return movies, verified

    metadata = verified.copy()

    for column in ["Year", "Language", "Country", "Wikidata_ID"]:
        if column not in metadata.columns:
            metadata[column] = None

    if "Status" in metadata.columns:
        status = metadata["Status"].fillna("").astype(str).str.lower()
        verified_rows = status.str.contains("verified")

        if verified_rows.any():
            metadata = metadata.loc[verified_rows].copy()

    movies["_match_name"] = normalize_name(movies["Name"])
    metadata["_match_name"] = normalize_name(metadata["Name"])

    movies["_match_year"] = movies["Year"]
    metadata["_match_year"] = prepare_year(metadata["Year"])

    metadata = metadata.drop_duplicates(
        subset=["_match_name", "_match_year"],
        keep="first",
    )

    metadata_columns = [
        "_match_name",
        "_match_year",
        "Wikidata_ID",
        "Language",
        "Country",
    ]

    merged = movies.merge(
        metadata[metadata_columns],
        on=["_match_name", "_match_year"],
        how="left",
    )

    merged.drop(
        columns=["_match_name", "_match_year"],
        inplace=True,
        errors="ignore",
    )

    for column in ["Language", "Country"]:
        merged[column] = (
            merged[column]
            .fillna("Unknown")
            .astype(str)
            .str.strip()
        )

        merged.loc[
            merged[column].str.lower().isin(["", "nan", "none"]),
            column,
        ] = "Unknown"

    return merged, verified


movies, verified_source = load_regional_data()


# ============================================================
# VALIDATE DATA
# ============================================================

if movies.empty:
    st.error(
        "Movie dataset could not be loaded. "
        "Check data/processed/indian_movies_cleaned.csv."
    )
    st.stop()


# ============================================================
# HERO SECTION
# ============================================================

st.markdown("""
<div class="regional-hero">
    <div class="regional-eyebrow">
        BHARATCINEMA DNA · MODULE 4
    </div>
    <div class="regional-title">
        Regional Cinema Intelligence
    </div>
    <p class="regional-subtitle">
        Discover the diversity of Indian cinema through language
        representation, regional film patterns, genre preferences
        and audience ratings.
    </p>
</div>
""", unsafe_allow_html=True)


# ============================================================
# METADATA COUNTS
# ============================================================

total_movies = len(movies)

verified_movies = (
    movies["Wikidata_ID"].notna().sum()
    if "Wikidata_ID" in movies.columns
    else 0
)

regional = movies[
    movies["Language"].fillna("Unknown").str.lower() != "unknown"
].copy()

language_movie_count = len(regional)

metadata_coverage = (
    verified_movies / total_movies * 100
    if total_movies else 0
)

regional_coverage = (
    language_movie_count / total_movies * 100
    if total_movies else 0
)

not_verified = max(total_movies - verified_movies, 0)


# ============================================================
# SIDEBAR FILTERS
# ============================================================

st.sidebar.markdown("---")
st.sidebar.markdown("## Regional Cinema Filters")

available_languages = sorted(
    regional["Language"].dropna().unique().tolist()
)

selected_languages = st.sidebar.multiselect(
    "Select Languages",
    options=available_languages,
    default=available_languages,
)

valid_years = movies["Year"].dropna()

if not valid_years.empty:
    min_year = int(valid_years.min())
    max_year = int(valid_years.max())

    if min_year == max_year:
        selected_year_range = (min_year, max_year)
    else:
        selected_year_range = st.sidebar.slider(
            "Release Year Range",
            min_value=min_year,
            max_value=max_year,
            value=(min_year, max_year),
        )
else:
    selected_year_range = None


# ============================================================
# APPLY FILTERS
# ============================================================

filtered = regional.copy()

if selected_languages:
    filtered = filtered[
        filtered["Language"].isin(selected_languages)
    ]
else:
    filtered = filtered.iloc[0:0]

if selected_year_range:
    filtered = filtered[
        filtered["Year"].between(
            selected_year_range[0],
            selected_year_range[1],
        )
    ]


# ============================================================
# METADATA NOTICE - CUSTOM DARK BOX
# ============================================================

st.markdown(
    f"""
    <div class="metadata-notice">
        Verified language coverage: {language_movie_count:,}
        of {total_movies:,} movies ({regional_coverage:.1f}%).
        Regional analysis uses verified metadata only.
        Unverified records are not assigned guessed languages.
    </div>
    """,
    unsafe_allow_html=True,
)


# ============================================================
# KPI CARDS
# ============================================================

c1, c2, c3, c4 = st.columns(4)

c1.metric("Total Movies", f"{total_movies:,}")
c2.metric("Verified Metadata", f"{verified_movies:,}")
c3.metric("Not Verified", f"{not_verified:,}")
c4.metric("Metadata Coverage", f"{metadata_coverage:.1f}%")

st.markdown("---")


# ============================================================
# CHART STYLING
# ============================================================

def style_chart(fig, height=430):
    fig.update_layout(
        template="plotly_dark",
        height=height,
        paper_bgcolor=CARD,
        plot_bgcolor=CARD,
        font=dict(
            family="Arial",
            color=TEXT,
            size=12,
        ),
        title=dict(
            font=dict(
                color=LIGHT_GOLD,
                size=19,
            ),
            x=0.02,
            xanchor="left",
        ),
        legend=dict(
            font=dict(color=TEXT),
            bgcolor="rgba(0,0,0,0)",
        ),
        margin=dict(
            l=25,
            r=25,
            t=70,
            b=40,
        ),
    )

    fig.update_xaxes(
        title_font=dict(color=LIGHT_GOLD),
        tickfont=dict(color="#E0DED8"),
        gridcolor="rgba(212,175,101,0.13)",
        zerolinecolor="rgba(212,175,101,0.3)",
    )

    fig.update_yaxes(
        title_font=dict(color=LIGHT_GOLD),
        tickfont=dict(color="#E0DED8"),
        gridcolor="rgba(212,175,101,0.13)",
        zerolinecolor="rgba(212,175,101,0.3)",
    )

    return fig


def section_heading(title, description):
    st.markdown(
        f'<div class="section-heading">{title}</div>'
        f'<div class="section-description">{description}</div>',
        unsafe_allow_html=True,
    )


# ============================================================
# LANGUAGE-WISE CINEMA OVERVIEW
# ============================================================

section_heading(
    "Language-wise Cinema Overview",
    "Compare verified movie records across available languages.",
)

if filtered.empty:
    st.warning(
        "No verified movie records match the selected filters. "
        "Try selecting different languages or a wider year range."
    )
else:
    language_counts = (
        filtered["Language"]
        .value_counts()
        .reset_index()
    )

    language_counts.columns = ["Language", "Movies"]

    left, right = st.columns(2)

    with left:
        fig = px.bar(
            language_counts.sort_values("Movies"),
            x="Movies",
            y="Language",
            orientation="h",
            title="Verified Movies by Language",
            text="Movies",
            color="Movies",
            color_continuous_scale=[
                "#6D542F",
                "#B88B3B",
                "#F0D9A5",
            ],
        )

        fig.update_traces(
            textposition="outside",
            textfont_color=LIGHT_GOLD,
        )

        fig.update_layout(
            coloraxis_showscale=False,
            xaxis_title="Number of Movies",
            yaxis_title="Language",
        )

        st.plotly_chart(
            style_chart(fig),
            use_container_width=True,
        )

    with right:
        country_data = filtered[
            filtered["Country"].str.lower() != "unknown"
        ]

        if not country_data.empty:
            country_counts = (
                country_data["Country"]
                .value_counts()
                .head(10)
                .reset_index()
            )

            country_counts.columns = ["Country", "Movies"]

            fig = px.pie(
                country_counts,
                names="Country",
                values="Movies",
                title="Country of Origin",
                hole=0.52,
                color_discrete_sequence=[
                    "#D4AF65",
                    "#A9823E",
                    "#F0D9A5",
                    "#806334",
                    "#C49B55",
                    "#69532F",
                ],
            )

            fig.update_traces(
                textposition="inside",
                textinfo="percent+label",
            )

            st.plotly_chart(
                style_chart(fig),
                use_container_width=True,
            )
        else:
            st.info(
                "Country information is not available for the "
                "selected verified records."
            )


# ============================================================
# REGIONAL PRODUCTION TRENDS
# ============================================================

st.markdown("---")

section_heading(
    "Regional Production Trends",
    "Explore verified language representation across decades.",
)

decade_data = filtered.dropna(subset=["Year"]).copy()

if not decade_data.empty:
    decade_data["Decade"] = (
        (decade_data["Year"] // 10) * 10
    ).astype(int).astype(str) + "s"

    decade_language = (
        decade_data.groupby(["Decade", "Language"])
        .size()
        .reset_index(name="Movies")
    )

    fig = px.bar(
        decade_language,
        x="Decade",
        y="Movies",
        color="Language",
        barmode="stack",
        title="Verified Regional Movies Across Decades",
        color_discrete_sequence=[
            "#D4AF65",
            "#A9823E",
            "#F0D9A5",
            "#806334",
            "#C49B55",
            "#69532F",
        ],
    )

    fig.update_layout(
        xaxis_title="Decade",
        yaxis_title="Number of Movies",
    )

    st.plotly_chart(
        style_chart(fig, 460),
        use_container_width=True,
    )
else:
    st.info(
        "Year information is not available for the selected records."
    )


# ============================================================
# GENRE PREFERENCES
# ============================================================

st.markdown("---")

section_heading(
    "Genre Preferences by Language",
    "Compare genre representation across verified language records.",
)

genre_data = filtered.copy()

genre_data["Primary_Genre"] = (
    genre_data["Primary_Genre"]
    .fillna("Unknown")
    .astype(str)
)

genre_data = genre_data[
    ~genre_data["Primary_Genre"].str.lower().isin(
        ["unknown", "", "nan", "none"]
    )
]

if not genre_data.empty:
    genre_counts = (
        genre_data.groupby(["Language", "Primary_Genre"])
        .size()
        .reset_index(name="Movies")
    )

    fig = px.bar(
        genre_counts,
        x="Language",
        y="Movies",
        color="Primary_Genre",
        barmode="group",
        title="Genre Distribution Across Languages",
        color_discrete_sequence=[
            "#D4AF65",
            "#A9823E",
            "#F0D9A5",
            "#806334",
            "#C49B55",
            "#69532F",
        ],
    )

    fig.update_layout(
        xaxis_title="Language",
        yaxis_title="Number of Movies",
        legend_title="Genre",
    )

    st.plotly_chart(
        style_chart(fig, 460),
        use_container_width=True,
    )
else:
    st.info(
        "Genre information is not available for the selected records."
    )


# ============================================================
# AUDIENCE RATING INTELLIGENCE
# ============================================================

st.markdown("---")

section_heading(
    "Audience Rating Intelligence",
    "Compare available audience ratings across verified languages.",
)

rating_data = filtered.copy()

rating_data["Rating"] = pd.to_numeric(
    rating_data["Rating"],
    errors="coerce",
)

rating_data = rating_data.dropna(subset=["Rating"])

if not rating_data.empty:
    rating_summary = (
        rating_data.groupby("Language")["Rating"]
        .agg(["mean", "count"])
        .reset_index()
    )

    rating_summary.columns = [
        "Language",
        "Average Rating",
        "Movie Count",
    ]

    rating_summary["Average Rating"] = (
        rating_summary["Average Rating"].round(2)
    )

    fig = px.bar(
        rating_summary.sort_values(
            "Average Rating",
            ascending=False,
        ),
        x="Language",
        y="Average Rating",
        text="Average Rating",
        title="Average Audience Rating by Language",
        color="Average Rating",
        color_continuous_scale=[
            "#806334",
            "#B88B3B",
            "#F0D9A5",
        ],
    )

    fig.update_traces(
        textposition="outside",
        textfont_color=LIGHT_GOLD,
    )

    fig.update_layout(
        coloraxis_showscale=False,
        xaxis_title="Language",
        yaxis_title="Average Rating",
    )

    st.plotly_chart(
        style_chart(fig),
        use_container_width=True,
    )

    st.dataframe(
        rating_summary.sort_values(
            "Average Rating",
            ascending=False,
        ),
        use_container_width=True,
        hide_index=True,
    )
else:
    st.info(
        "No audience ratings are available for the selected records."
    )


# ============================================================
# VERIFIED REGIONAL MOVIE EXPLORER
# ============================================================

st.markdown("---")

section_heading(
    "Verified Regional Movie Explorer",
    "Explore movie records with verified language metadata.",
)

display_columns = [
    column
    for column in [
        "Name",
        "Year",
        "Language",
        "Country",
        "Primary_Genre",
        "Genre",
        "Rating",
        "Director",
        "Wikidata_ID",
    ]
    if column in filtered.columns
]

if not filtered.empty and display_columns:

    explorer = filtered[display_columns].copy()

    search_text = st.text_input(
        "Search Movie",
        placeholder="Enter a movie name...",
    )

    if search_text:
        explorer = explorer[
            explorer["Name"]
            .fillna("")
            .astype(str)
            .str.contains(
                search_text,
                case=False,
                na=False,
            )
        ]

    st.caption(
        f"Showing {len(explorer):,} verified regional movie records."
    )

    st.dataframe(
        explorer.sort_values(
            "Year",
            ascending=False,
            na_position="last",
        ),
        use_container_width=True,
        hide_index=True,
    )

    csv_data = explorer.to_csv(
        index=False
    ).encode("utf-8-sig")

    st.download_button(
        label="Download Regional Movie Data (CSV)",
        data=csv_data,
        file_name="bharatcinema_verified_regional_movies.csv",
        mime="text/csv",
    )

else:
    st.info(
        "No movie records are available for the current filters."
    )


# ============================================================
# DATA COVERAGE AND TRANSPARENCY
# ============================================================

st.markdown("---")

section_heading(
    "Data Coverage and Transparency",
    "Understand the scope and limitations of regional cinema analysis.",
)

col1, col2 = st.columns(2)

with col1:
    st.metric(
        "Movies with Verified Language",
        f"{language_movie_count:,}",
    )

with col2:
    st.metric(
        "Movies Without Verified Language",
        f"{total_movies - language_movie_count:,}",
    )


# ============================================================
# FOOTER
# ============================================================

st.markdown("""
<div class="data-footer">
    <div class="data-footer-title">
        DATA SOURCE & METHODOLOGY
    </div>
    <div class="data-footer-text">
        Source: Indian movies cleaned dataset and verified
        Wikidata Version 5 metadata subset. Regional charts
        include only records with available verified language
        information. Unknown or unverified language values
        are not inferred.
    </div>
</div>
""", unsafe_allow_html=True)
