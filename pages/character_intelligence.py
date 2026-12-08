
from pathlib import Path
from itertools import combinations
import re

import pandas as pd
import plotly.express as px
import streamlit as st


# ============================================================
# 1. CONFIGURATION
# ============================================================

BASE_DIR = Path(__file__).resolve().parent.parent

DATA_PATH = (
    BASE_DIR
    / "data"
    / "processed"
    / "indian_movies_cleaned.csv"
)

GOLD = "#D4AF65"
GOLD_LIGHT = "#F0D9A5"
BG = "#101114"
CARD = "#191B20"
TEXT = "#F4F0E8"
MUTED = "#A6A19A"


# ============================================================
# 2. PAGE STYLING
# ============================================================

st.markdown(
    """
    <style>
    .ci-hero {
        background: linear-gradient(120deg, #1C1B19, #292319);
        border: 1px solid #66512D;
        border-radius: 18px;
        padding: 34px;
        margin-bottom: 22px;
    }

    .ci-eyebrow {
        color: #D4AF65;
        font-size: 12px;
        font-weight: 700;
        letter-spacing: 2px;
    }

    .ci-title {
        color: #F4F0E8;
        font-size: 36px;
        font-weight: 800;
        margin: 12px 0;
    }

    .ci-subtitle {
        color: #B9B2A5;
        font-size: 15px;
        line-height: 1.8;
    }

    .ci-card {
        background: linear-gradient(145deg, #20232A, #17191E);
        border: 1px solid #35312A;
        border-radius: 14px;
        padding: 19px;
        min-height: 112px;
    }

    .ci-card-label {
        color: #A6A19A;
        font-size: 11px;
        font-weight: 700;
        letter-spacing: 1.3px;
    }

    .ci-card-value {
        color: #D4AF65;
        font-size: 27px;
        font-weight: 800;
        margin-top: 12px;
    }

    .ci-note {
        background: #201D18;
        border: 1px solid #66512D;
        border-radius: 10px;
        padding: 14px 17px;
        color: #E4D5B8;
        font-size: 13px;
        line-height: 1.7;
        margin-bottom: 24px;
    }

    .ci-section {
        color: #F0D9A5;
        font-size: 21px;
        font-weight: 750;
        margin-top: 20px;
        margin-bottom: 12px;
    }

    [data-testid="stMultiSelect"] [data-baseweb="tag"] {
        background: #594522 !important;
        border: 1px solid #D4AF65 !important;
        color: #F0D9A5 !important;
    }

    [data-testid="stMetricValue"] {
        color: #D4AF65;
    }

    div[data-testid="stDownloadButton"] button {
        background: #D4AF65;
        color: #17130D;
        border: none;
        font-weight: 700;
        border-radius: 8px;
    }

    div[data-testid="stDownloadButton"] button:hover {
        background: #F0D9A5;
        color: #17130D;
    }
    </style>
    """,
    unsafe_allow_html=True
)


# ============================================================
# 3. LOAD DATASET
# ============================================================

@st.cache_data
def load_data(path):

    df = pd.read_csv(path)

    required_columns = [
        "Name",
        "Year",
        "Duration",
        "Genre",
        "Rating",
        "Votes",
        "Director",
        "Actor 1",
        "Actor 2",
        "Actor 3",
        "Decade",
        "Primary_Genre"
    ]

    missing_columns = [
        column
        for column in required_columns
        if column not in df.columns
    ]

    if missing_columns:
        raise ValueError(
            "Dataset is missing these columns: "
            + ", ".join(missing_columns)
        )

    numeric_columns = [
        "Year",
        "Duration",
        "Rating",
        "Votes",
        "Decade"
    ]

    for column in numeric_columns:
        df[column] = pd.to_numeric(
            df[column],
            errors="coerce"
        )

    text_columns = [
        "Name",
        "Genre",
        "Director",
        "Actor 1",
        "Actor 2",
        "Actor 3",
        "Primary_Genre"
    ]

    for column in text_columns:
        df[column] = (
            df[column]
            .fillna("")
            .astype(str)
            .str.strip()
        )

    df["Name"] = df["Name"].replace(
        "",
        "Unknown Movie"
    )

    return df


if not DATA_PATH.exists():
    st.error(f"Dataset not found: {DATA_PATH}")
    st.stop()

try:
    movies = load_data(DATA_PATH)

except Exception as error:
    st.error(f"Dataset loading error: {error}")
    st.stop()


# ============================================================
# 4. HELPER FUNCTIONS
# ============================================================

def clean_actor_name(value):

    if pd.isna(value):
        return ""

    value = str(value).strip()

    if value.lower() in [
        "",
        "nan",
        "none",
        "unknown",
        "not available",
        "n/a"
    ]:
        return ""

    return re.sub(r"\s+", " ", value)


def split_genres(value):

    if not isinstance(value, str) or not value.strip():
        return []

    return [
        item.strip()
        for item in re.split(r"[,/|]", value)
        if item.strip()
    ]


def format_number(value):

    if pd.isna(value):
        return "N/A"

    return f"{value:,.0f}"


def metric_card(label, value):

    st.markdown(
        f"""
        <div class="ci-card">
            <div class="ci-card-label">{label}</div>
            <div class="ci-card-value">{value}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


def style_chart(fig, height=370):

    fig.update_layout(
        height=height,
        paper_bgcolor=BG,
        plot_bgcolor=BG,
        font=dict(
            color=TEXT,
            family="Arial"
        ),
        title_font=dict(
            color=GOLD,
            size=17
        ),
        margin=dict(
            l=25,
            r=25,
            t=60,
            b=40
        ),
        legend=dict(
            bgcolor="rgba(0,0,0,0)",
            font=dict(color=TEXT)
        ),
        xaxis=dict(
            gridcolor="#333333",
            zerolinecolor="#444444"
        ),
        yaxis=dict(
            gridcolor="#333333",
            zerolinecolor="#444444"
        )
    )

    return fig


# ============================================================
# 5. BUILD ACTOR RECORDS
# ============================================================

actor_records = []

actor_columns = [
    "Actor 1",
    "Actor 2",
    "Actor 3"
]

for movie_index, row in movies.iterrows():

    movie_actors = []

    for column in actor_columns:

        actor = clean_actor_name(row[column])

        if actor and actor not in movie_actors:
            movie_actors.append(actor)

    for actor in movie_actors:

        actor_records.append({

            "Movie_Index": movie_index,

            "Actor": actor,

            "Movie": row["Name"],

            "Year": row["Year"],

            "Rating": row["Rating"],

            "Votes": row["Votes"],

            "Genre": row["Genre"],

            "Primary_Genre": row["Primary_Genre"],

            "Director": row["Director"],

            "Decade": row["Decade"],

        })


actor_df = pd.DataFrame(
    actor_records,
    columns=[
        "Movie_Index",
        "Actor",
        "Movie",
        "Year",
        "Rating",
        "Votes",
        "Genre",
        "Primary_Genre",
        "Director",
        "Decade"
    ]
)


if actor_df.empty:
    st.warning("No actor information is available.")
    st.stop()


# ============================================================
# 6. BUILD COLLABORATION RECORDS
# ============================================================

collaboration_records = []

for movie_index, group in actor_df.groupby("Movie_Index"):

    actors = group["Actor"].dropna().tolist()

    # Keep valid actor names only.
    clean_actors = [
        str(actor).strip()
        for actor in actors
        if pd.notna(actor) and str(actor).strip()
    ]

    # Convert to strings and sort safely.
    clean_actors = sorted(
        set(clean_actors),
        key=str.casefold
    )

    # Generate unique actor pairs for each movie.
    for actor_a, actor_b in combinations(clean_actors, 2):

        collaboration_records.append({

            "Movie_Index": movie_index,

            "Actor 1": actor_a,

            "Actor 2": actor_b,

            "Movie": group["Movie"].iloc[0]

        })


collaboration_df = pd.DataFrame(
    collaboration_records,
    columns=[
        "Movie_Index",
        "Actor 1",
        "Actor 2",
        "Movie"
    ]
)


# ============================================================
# 7. HERO SECTION
# ============================================================

st.html("""
<div class="ci-hero">

    <div class="ci-eyebrow">
        BHARATCINEMA DNA • MODULE 05
    </div>

    <div class="ci-title">
        Character Intelligence
    </div>

    <div class="ci-subtitle">
        Discover the people behind Indian cinema through
        actor filmographies, collaborations, genre
        associations and career patterns.
    </div>

</div>
""")


st.markdown(
    """
    <div class="ci-note">
        <b>Dataset transparency:</b>
        The current dataset contains actor credits but does not
        include fictional character names, dialogue or character
        roles. This module therefore analyses actor intelligence
        rather than claiming character-level insights.
    </div>
    """,
    unsafe_allow_html=True
)


# ============================================================
# 8. SIDEBAR FILTERS
# ============================================================

st.sidebar.markdown("## 🧠 CHARACTER INTELLIGENCE")

st.sidebar.caption(
    "Explore actor patterns in the Indian cinema database."
)

available_genres = sorted({

    genre

    for value in movies["Primary_Genre"]

    for genre in split_genres(value)

})

available_decades = sorted(
    movies["Decade"].dropna().unique().tolist()
)


with st.sidebar.expander(
    "Analysis Filters",
    expanded=True
):

    selected_genres = st.multiselect(
        "Select genres",
        options=available_genres
    )

    selected_decades = st.multiselect(
        "Select decades",
        options=available_decades,
        format_func=lambda value: f"{int(value)}s"
    )

    minimum_rating = st.slider(
        "Minimum rating",
        min_value=0.0,
        max_value=10.0,
        value=0.0,
        step=0.5
    )

    minimum_movies = st.slider(
        "Minimum actor film count",
        min_value=1,
        max_value=20,
        value=1
    )


# ============================================================
# 9. APPLY FILTERS
# ============================================================

filtered_movies = movies.copy()

if selected_genres:

    filtered_movies = filtered_movies[
        filtered_movies["Primary_Genre"].apply(
            lambda value: any(
                genre in split_genres(value)
                for genre in selected_genres
            )
        )
    ]


if selected_decades:

    filtered_movies = filtered_movies[
        filtered_movies["Decade"].isin(selected_decades)
    ]


filtered_movies = filtered_movies[
    filtered_movies["Rating"].isna()
    | (filtered_movies["Rating"] >= minimum_rating)
]


filtered_actor_df = actor_df[
    actor_df["Movie_Index"].isin(filtered_movies.index)
].copy()


filtered_collaborations = collaboration_df[
    collaboration_df["Movie_Index"].isin(filtered_movies.index)
].copy()


# ============================================================
# 10. ACTOR STATISTICS
# ============================================================

actor_stats = (

    filtered_actor_df

    .groupby("Actor")

    .agg(

        Movie_Count=("Movie_Index", "nunique"),

        Average_Rating=("Rating", "mean"),

        First_Year=("Year", "min"),

        Last_Year=("Year", "max"),

        Director_Count=("Director", "nunique")

    )

    .reset_index()

)


actor_stats = actor_stats[
    actor_stats["Movie_Count"] >= minimum_movies
].copy()


actor_stats = actor_stats.sort_values(
    "Movie_Count",
    ascending=False
)


total_actors = filtered_actor_df["Actor"].nunique()

total_movies = len(filtered_movies)

total_collaborations = len(filtered_collaborations)

average_rating = filtered_movies["Rating"].mean()


# ============================================================
# 11. KPI OVERVIEW
# ============================================================

st.markdown(
    '<div class="ci-section">Cinema Intelligence Overview</div>',
    unsafe_allow_html=True
)

col1, col2, col3, col4 = st.columns(4)

with col1:
    metric_card(
        "TOTAL ACTORS",
        format_number(total_actors)
    )

with col2:
    metric_card(
        "MOVIES ANALYSED",
        format_number(total_movies)
    )

with col3:
    metric_card(
        "COLLABORATIONS",
        format_number(total_collaborations)
    )

with col4:
    metric_card(
        "AVERAGE RATING",
        f"{average_rating:.2f}/10"
        if pd.notna(average_rating)
        else "N/A"
    )


st.divider()


# ============================================================
# 12. ANALYSIS TABS
# ============================================================

tab1, tab2, tab3, tab4, tab5 = st.tabs([
    "📊 Actor Overview",
    "🎬 Filmography",
    "🤝 Collaborations",
    "🎭 Genre Intelligence",
    "🔎 Actor Explorer"
])


# ============================================================
# TAB 1: ACTOR OVERVIEW
# ============================================================

with tab1:

    st.subheader("Top Actors by Film Count")

    if not actor_stats.empty:

        top_actors = actor_stats.head(15).sort_values(
            "Movie_Count",
            ascending=True
        )

        fig = px.bar(
            top_actors,
            x="Movie_Count",
            y="Actor",
            orientation="h",
            text="Movie_Count",
            title="Top 15 Actors in the Dataset",
            color="Movie_Count",
            color_continuous_scale=[
                "#594522",
                "#D4AF65"
            ]
        )

        fig.update_traces(
            textposition="outside"
        )

        st.plotly_chart(
            style_chart(fig, 500),
            use_container_width=True
        )

    else:

        st.info("No actors match the selected filters.")


    col1, col2 = st.columns(2)

    with col1:

        st.subheader("Actor Rating Analysis")

        rating_data = actor_stats.dropna(
            subset=["Average_Rating"]
        ).sort_values(
            "Average_Rating",
            ascending=False
        ).head(10)

        if not rating_data.empty:

            fig = px.bar(
                rating_data,
                x="Actor",
                y="Average_Rating",
                title="Top Actor Average Ratings",
                color="Average_Rating",
                color_continuous_scale=[
                    "#594522",
                    "#D4AF65"
                ]
            )

            fig.update_layout(
                xaxis_tickangle=-35,
                yaxis_range=[0, 10]
            )

            st.plotly_chart(
                style_chart(fig),
                use_container_width=True
            )

        else:

            st.info("Rating information unavailable.")


    with col2:

        st.subheader("Actor Career Timeline")

        timeline = actor_stats.dropna(
            subset=["First_Year", "Last_Year"]
        ).head(12).copy()

        if not timeline.empty:

            timeline["Career_Length"] = (
                timeline["Last_Year"]
                - timeline["First_Year"]
            )

            fig = px.bar(
                timeline,
                x="Actor",
                y="Career_Length",
                title="Recorded Career Span",
                color="Career_Length",
                color_continuous_scale=[
                    "#594522",
                    "#D4AF65"
                ]
            )

            fig.update_layout(
                xaxis_tickangle=-35,
                yaxis_title="Years between recorded films"
            )

            st.plotly_chart(
                style_chart(fig),
                use_container_width=True
            )

        else:

            st.info("Career timeline unavailable.")


# ============================================================
# TAB 2: FILMOGRAPHY
# ============================================================

with tab2:

    st.subheader("Actor Filmography")

    available_actors = sorted(
        filtered_actor_df["Actor"].dropna().unique().tolist(),
        key=str.casefold
    )

    if available_actors:

        selected_actor = st.selectbox(
            "Choose an actor",
            available_actors,
            key="filmography_actor"
        )

        actor_movies = filtered_actor_df[
            filtered_actor_df["Actor"] == selected_actor
        ].copy()

        actor_movies = actor_movies.drop_duplicates(
            subset=["Movie_Index"]
        )

        actor_movies = actor_movies.sort_values(
            "Year",
            ascending=True,
            na_position="last"
        )

        col1, col2, col3 = st.columns(3)

        with col1:

            metric_card(
                "MOVIES",
                format_number(len(actor_movies))
            )

        with col2:

            actor_rating = actor_movies["Rating"].mean()

            metric_card(
                "AVERAGE RATING",
                f"{actor_rating:.2f}/10"
                if pd.notna(actor_rating)
                else "N/A"
            )

        with col3:

            active_years = actor_movies["Year"].dropna()

            career_span = (
                f"{int(active_years.min())} – {int(active_years.max())}"
                if not active_years.empty
                else "N/A"
            )

            metric_card(
                "CAREER SPAN",
                career_span
            )


        st.markdown("### Filmography Timeline")

        timeline = actor_movies.dropna(
            subset=["Year"]
        ).copy()

        if not timeline.empty:

            # Plotly size must be numeric and positive.
            timeline["Plot_Votes"] = (
                timeline["Votes"]
                .fillna(1)
                .clip(lower=1)
            )

            timeline["Plot_Rating"] = (
                timeline["Rating"].fillna(0)
            )

            fig = px.scatter(
                timeline,
                x="Year",
                y="Plot_Rating",
                hover_name="Movie",
                size="Plot_Votes",
                color="Rating",
                color_continuous_scale=[
                    "#594522",
                    "#D4AF65"
                ],
                title=f"{selected_actor}: Movie Ratings Over Time"
            )

            fig.update_layout(
                yaxis_title="Rating",
                xaxis_title="Release Year",
                yaxis_range=[0, 10]
            )

            st.plotly_chart(
                style_chart(fig),
                use_container_width=True
            )

        else:

            st.info("Release-year information unavailable.")


        st.markdown("### Movie Records")

        display_columns = [
            "Movie",
            "Year",
            "Genre",
            "Rating",
            "Votes",
            "Director"
        ]

        st.dataframe(
            actor_movies[display_columns].rename(
                columns={
                    "Movie": "Movie Name",
                    "Year": "Release Year",
                    "Genre": "Genre",
                    "Rating": "Rating",
                    "Votes": "Votes",
                    "Director": "Director"
                }
            ),
            use_container_width=True,
            hide_index=True
        )

        csv = actor_movies[display_columns].to_csv(
            index=False
        ).encode("utf-8")

        st.download_button(
            "Download Filmography CSV",
            data=csv,
            file_name="actor_filmography.csv",
            mime="text/csv"
        )

    else:

        st.info("No actor records available.")


# ============================================================
# TAB 3: COLLABORATION INTELLIGENCE
# ============================================================

with tab3:

    st.subheader("Actor Collaboration Network")

    if not filtered_collaborations.empty:

        collaboration_counts = (

            filtered_collaborations

            .groupby(["Actor 1", "Actor 2"])

            .agg(
                Movie_Count=("Movie_Index", "nunique")
            )

            .reset_index()

            .sort_values(
                "Movie_Count",
                ascending=False
            )

        )

        st.markdown("### Most Frequent Actor Collaborations")

        top_pairs = collaboration_counts.head(15).copy()

        top_pairs["Actor Pair"] = (
            top_pairs["Actor 1"]
            + " × "
            + top_pairs["Actor 2"]
        )

        top_pairs = top_pairs.sort_values(
            "Movie_Count",
            ascending=True
        )

        fig = px.bar(
            top_pairs,
            x="Movie_Count",
            y="Actor Pair",
            orientation="h",
            title="Top Actor Collaborations",
            color="Movie_Count",
            color_continuous_scale=[
                "#594522",
                "#D4AF65"
            ]
        )

        st.plotly_chart(
            style_chart(fig, 500),
            use_container_width=True
        )

        st.markdown("### Collaboration Records")

        st.dataframe(
            collaboration_counts.rename(
                columns={
                    "Actor 1": "Actor One",
                    "Actor 2": "Actor Two",
                    "Movie_Count": "Shared Movies"
                }
            ),
            use_container_width=True,
            hide_index=True
        )

        csv = collaboration_counts.to_csv(
            index=False
        ).encode("utf-8")

        st.download_button(
            "Download Collaboration Data",
            data=csv,
            file_name="actor_collaborations.csv",
            mime="text/csv"
        )

    else:

        st.info(
            "No actor collaborations found for these filters."
        )


# ============================================================
# TAB 4: GENRE INTELLIGENCE
# ============================================================

with tab4:

    st.subheader("Actor Genre Associations")

    genre_records = []

    for _, row in filtered_actor_df.iterrows():

        genres = split_genres(row["Genre"])

        for genre in genres:

            genre_records.append({
                "Actor": row["Actor"],
                "Genre": genre,
                "Movie_Index": row["Movie_Index"],
                "Rating": row["Rating"]
            })


    genre_df = pd.DataFrame(
        genre_records,
        columns=[
            "Actor",
            "Genre",
            "Movie_Index",
            "Rating"
        ]
    )

    if not genre_df.empty:

        genre_summary = (

            genre_df

            .groupby("Genre")

            .agg(
                Movie_Count=("Movie_Index", "nunique"),
                Actor_Count=("Actor", "nunique"),
                Average_Rating=("Rating", "mean")
            )

            .reset_index()

            .sort_values(
                "Movie_Count",
                ascending=False
            )

        )

        col1, col2 = st.columns(2)

        with col1:

            fig = px.pie(
                genre_summary,
                names="Genre",
                values="Movie_Count",
                hole=0.55,
                title="Movie Distribution by Genre",
                color_discrete_sequence=[
                    "#D4AF65",
                    "#A98443",
                    "#80602F",
                    "#594522",
                    "#3D3325"
                ]
            )

            fig.update_layout(
                paper_bgcolor=BG,
                font=dict(color=TEXT),
                height=400
            )

            st.plotly_chart(
                fig,
                use_container_width=True
            )


        with col2:

            fig = px.bar(
                genre_summary.head(12),
                x="Genre",
                y="Actor_Count",
                title="Actors Associated with Each Genre",
                color="Actor_Count",
                color_continuous_scale=[
                    "#594522",
                    "#D4AF65"
                ]
            )

            fig.update_layout(
                xaxis_tickangle=-35
            )

            st.plotly_chart(
                style_chart(fig, 400),
                use_container_width=True
            )


        st.markdown("### Genre Statistics")

        st.dataframe(
            genre_summary,
            use_container_width=True,
            hide_index=True
        )

        csv = genre_summary.to_csv(
            index=False
        ).encode("utf-8")

        st.download_button(
            "Download Genre Statistics",
            data=csv,
            file_name="actor_genre_statistics.csv",
            mime="text/csv"
        )

    else:

        st.info("Genre information is unavailable.")


# ============================================================
# TAB 5: ACTOR EXPLORER
# ============================================================

with tab5:

    st.subheader("Search and Explore Actors")

    search_query = st.text_input(
        "Search actor name",
        placeholder="Enter an actor's name..."
    )

    search_results = actor_stats.copy()

    if search_query.strip():

        search_results = search_results[
            search_results["Actor"].str.contains(
                search_query.strip(),
                case=False,
                na=False
            )
        ]


    if not search_results.empty:

        display_results = search_results.rename(
            columns={
                "Actor": "Actor Name",
                "Movie_Count": "Movies",
                "Average_Rating": "Average Rating",
                "First_Year": "First Recorded Year",
                "Last_Year": "Last Recorded Year",
                "Director_Count": "Directors Worked With"
            }
        )

        st.dataframe(
            display_results,
            use_container_width=True,
            hide_index=True
        )

        csv = search_results.to_csv(
            index=False
        ).encode("utf-8")

        st.download_button(
            "Export Actor Intelligence",
            data=csv,
            file_name="actor_intelligence.csv",
            mime="text/csv"
        )

    else:

        st.info("No actors found. Try another search.")


# ============================================================
# 13. FOOTER
# ============================================================

st.html("""
<div style="
    text-align:center;
    color:#85817A;
    font-size:11px;
    letter-spacing:1.5px;
    padding:28px 10px;
    border-top:1px solid #35312A;
    margin-top:40px;
">
    <span style="color:#D4AF65;">
        BHARATCINEMA DNA
    </span>
    <br><br>
    ACTOR INTELLIGENCE • FILMOGRAPHY • COLLABORATIONS
    <br><br>
    POWERED BY PYTHON, PANDAS AND PLOTLY
</div>
""")
