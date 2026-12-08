
import re
from pathlib import Path

import pandas as pd
import streamlit as st
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


# --------------------------------------------------
# PAGE CONFIGURATION
# --------------------------------------------------

st.set_page_config(
    page_title="Movie Recommendation Engine | BharatCinema DNA",
    page_icon="🎬",
    layout="wide"
)

st.markdown("""
<style>
.stApp {
    background: #090909;
    color: #F5F5F5;
}
.block-container {
    padding-top: 2rem;
    padding-bottom: 3rem;
}
.hero {
    background: linear-gradient(120deg, #171717, #29200D);
    border: 1px solid #806323;
    border-radius: 16px;
    padding: 30px;
    margin-bottom: 25px;
}
.hero h1 {
    color: #D8B45A;
    margin-bottom: 8px;
}
.hero p {
    color: #C8C2B5;
    font-size: 16px;
}
.movie-card {
    background: #171717;
    border: 1px solid #39332A;
    border-radius: 12px;
    padding: 18px;
    min-height: 190px;
    margin-bottom: 12px;
}
.movie-card h3 {
    color: #D8B45A;
    font-size: 19px;
}
.movie-card p {
    color: #D0D0D0;
    font-size: 14px;
}
div[data-testid="stMetric"] {
    background: #171717;
    border: 1px solid #39332A;
    padding: 14px;
    border-radius: 10px;
}
.stButton button {
    background: #B38B35;
    color: #090909;
    border: none;
    font-weight: bold;
}
</style>
""", unsafe_allow_html=True)


# --------------------------------------------------
# HEADER
# --------------------------------------------------

st.markdown("""
<div class="hero">
    <h1>🎬 Movie Recommendation Engine</h1>
    <p>
        Discover your next favourite Indian movie through
        intelligent content-based recommendations.
    </p>
</div>
""", unsafe_allow_html=True)


# --------------------------------------------------
# DATASET
# --------------------------------------------------

BASE_DIR = Path(__file__).resolve().parent.parent
DATA_PATH = BASE_DIR / "data" / "processed" / "indian_movies_cleaned.csv"


@st.cache_data
def load_movies():
    data = pd.read_csv(DATA_PATH)

    required_columns = [
        "Name", "Year", "Genre", "Rating", "Votes",
        "Director", "Actor 1", "Actor 2", "Actor 3",
        "Decade", "Primary_Genre"
    ]

    missing = [col for col in required_columns if col not in data.columns]

    if missing:
        raise ValueError(f"Missing dataset columns: {missing}")

    data = data.copy()
    data["__row_id"] = range(len(data))

    for col in required_columns:
        if col not in ["Year", "Rating", "Votes"]:
            data[col] = data[col].fillna("").astype(str).str.strip()

    for col in ["Year", "Rating", "Votes"]:
        data[col] = pd.to_numeric(data[col], errors="coerce")

    data = data[data["Name"].ne("")].copy()
    data.reset_index(drop=True, inplace=True)

    return data


def clean_text(value):
    if pd.isna(value):
        return ""
    return re.sub(r"\s+", " ", str(value)).strip()


def split_genres(value):
    return [
        item.strip()
        for item in re.split(r"[,/|]", clean_text(value))
        if item.strip()
    ]


def create_movie_features(row):
    genres = split_genres(row["Genre"])
    primary = clean_text(row["Primary_Genre"])
    director = clean_text(row["Director"])

    actors = [
        clean_text(row["Actor 1"]),
        clean_text(row["Actor 2"]),
        clean_text(row["Actor 3"])
    ]

    decade = clean_text(row["Decade"])

    # Repeated tokens give important attributes more weight.
    features = []

    for genre in genres:
        features.extend([f"genre_{genre.lower()}"] * 3)

    if primary:
        features.extend([f"primary_{primary.lower()}"] * 3)

    if director:
        features.extend([f"director_{director.lower()}"] * 3)

    for actor in actors:
        if actor:
            features.extend([f"actor_{actor.lower()}"] * 2)

    if decade:
        features.extend([f"decade_{decade.lower()}"])

    return " ".join(features)


@st.cache_resource
def build_recommendation_model(feature_text):
    vectorizer = TfidfVectorizer(
        token_pattern=r"(?u)\b\w+\b",
        lowercase=True
    )
    matrix = vectorizer.fit_transform(feature_text)

    return vectorizer, matrix


# --------------------------------------------------
# LOAD AND PREPARE
# --------------------------------------------------

try:
    movies = load_movies()

except Exception as error:
    st.error(f"Unable to load the movie dataset: {error}")
    st.stop()


movies["__features"] = movies.apply(create_movie_features, axis=1)

try:
    vectorizer, movie_matrix = build_recommendation_model(
        tuple(movies["__features"].tolist())
    )
except Exception as error:
    st.error(f"Unable to build recommendation model: {error}")
    st.stop()


# --------------------------------------------------
# DATASET OVERVIEW
# --------------------------------------------------

col1, col2, col3 = st.columns(3)

with col1:
    st.metric("Movies Available", f"{len(movies):,}")

with col2:
    st.metric(
        "Unique Directors",
        f"{movies['Director'].replace('', pd.NA).nunique():,}"
    )

with col3:
    st.metric(
        "Unique Genres",
        f"{movies['Primary_Genre'].replace('', pd.NA).nunique():,}"
    )

st.divider()


# --------------------------------------------------
# MOVIE SELECTION
# --------------------------------------------------

st.subheader("🔍 Find Similar Movies")

movies["__label"] = movies.apply(
    lambda row: (
        f"{row['Name']} | "
        f"{int(row['Year']) if pd.notna(row['Year']) else 'Year unknown'} | "
        f"{row['Director'] or 'Director unknown'} | "
        f"ID {row['__row_id']}"
    ),
    axis=1
)

selected_label = st.selectbox(
    "Select a movie you enjoyed",
    options=movies["__label"].tolist(),
    index=None,
    placeholder="Search and select an Indian movie..."
)

col_a, col_b = st.columns([1, 1])

with col_a:
    recommendation_count = st.slider(
        "Number of recommendations",
        min_value=5,
        max_value=20,
        value=10
    )

with col_b:
    minimum_rating = st.slider(
        "Minimum recommended movie rating",
        min_value=0.0,
        max_value=10.0,
        value=0.0,
        step=0.5
    )


# --------------------------------------------------
# RECOMMENDATION ENGINE
# --------------------------------------------------

if selected_label:

    selected_index = movies.index[
        movies["__label"] == selected_label
    ][0]

    selected_movie = movies.iloc[selected_index]

    st.markdown("### Your Selected Movie")

    st.markdown(f"""
    <div class="movie-card">
        <h3>{selected_movie['Name']}</h3>
        <p><b>Year:</b> {selected_movie['Year'] if pd.notna(selected_movie['Year']) else 'Unknown'}</p>
        <p><b>Genre:</b> {selected_movie['Genre'] or 'Not available'}</p>
        <p><b>Director:</b> {selected_movie['Director'] or 'Not available'}</p>
        <p><b>Cast:</b> {', '.join([
            x for x in [
                selected_movie['Actor 1'],
                selected_movie['Actor 2'],
                selected_movie['Actor 3']
            ] if x
        ]) or 'Not available'}</p>
        <p><b>Rating:</b> {selected_movie['Rating'] if pd.notna(selected_movie['Rating']) else 'Not available'}</p>
    </div>
    """, unsafe_allow_html=True)

    similarities = cosine_similarity(
        movie_matrix[selected_index],
        movie_matrix
    ).flatten()

    results = movies.copy()
    results["Similarity"] = similarities

    # Exclude the selected dataset row.
    results = results[results.index != selected_index]

    # Keep movies with a usable rating when a rating filter is applied.
    results = results[
        results["Rating"].notna()
        & (results["Rating"] >= minimum_rating)
    ]

    # Similarity is the primary ranking factor.
    # Rating provides a small secondary preference.
    rating_reference = results["Rating"].fillna(0).clip(0, 10) / 10

    results["Recommendation Score"] = (
        results["Similarity"] * 0.90
        + rating_reference * 0.10
    )

    results = results.sort_values(
        ["Recommendation Score", "Similarity"],
        ascending=False
    ).head(recommendation_count)

    st.divider()
    st.subheader("✨ Recommended Movies")

    if results.empty:
        st.warning("No movies match this rating filter. Try lowering the minimum rating.")

    else:
        st.caption(
            "Recommendations are ranked using content similarity "
            "with a small rating contribution."
        )

        for start in range(0, len(results), 3):
            row_results = results.iloc[start:start + 3]
            columns = st.columns(3)

            for column, (_, movie) in zip(columns, row_results.iterrows()):
                with column:
                    year = (
                        int(movie["Year"])
                        if pd.notna(movie["Year"])
                        else "Unknown"
                    )

                    rating = (
                        f"{movie['Rating']:.1f}/10"
                        if pd.notna(movie["Rating"])
                        else "Not available"
                    )

                    score = movie["Similarity"] * 100

                    st.markdown(f"""
                    <div class="movie-card">
                        <h3>{movie['Name']}</h3>
                        <p><b>Year:</b> {year}</p>
                        <p><b>Genre:</b> {movie['Primary_Genre'] or 'Unknown'}</p>
                        <p><b>Director:</b> {movie['Director'] or 'Unknown'}</p>
                        <p><b>Rating:</b> {rating}</p>
                        <p><b>Content similarity:</b> {score:.1f}%</p>
                    </div>
                    """, unsafe_allow_html=True)

        export_columns = [
            "Name", "Year", "Genre", "Rating", "Director",
            "Actor 1", "Actor 2", "Actor 3",
            "Similarity", "Recommendation Score"
        ]

        export_data = results[export_columns].copy()
        export_data["Similarity"] = (
            export_data["Similarity"] * 100
        ).round(2)

        export_data["Recommendation Score"] = (
            export_data["Recommendation Score"] * 100
        ).round(2)

        st.download_button(
            "⬇️ Download Recommendations CSV",
            data=export_data.to_csv(index=False).encode("utf-8"),
            file_name="bharatcinema_recommendations.csv",
            mime="text/csv"
        )

else:
    st.info(
        "Select a movie above to generate personalized Indian movie recommendations."
    )


# --------------------------------------------------
# FOOTER
# --------------------------------------------------

st.divider()

st.caption(
    "BharatCinema DNA | Movie Recommendation Engine | "
    "Content-based filtering using TF-IDF and cosine similarity"
)
