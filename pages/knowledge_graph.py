
from pathlib import Path
from itertools import combinations

import pandas as pd
import networkx as nx
import plotly.graph_objects as go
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
    .kg-hero {
        background: linear-gradient(120deg, #1C1B19, #292319);
        border: 1px solid #66512D;
        border-radius: 18px;
        padding: 34px;
        margin-bottom: 22px;
    }

    .kg-eyebrow {
        color: #D4AF65;
        font-size: 12px;
        font-weight: 700;
        letter-spacing: 2px;
    }

    .kg-title {
        color: #F4F0E8;
        font-size: 36px;
        font-weight: 800;
        margin: 12px 0;
    }

    .kg-subtitle {
        color: #B9B2A5;
        font-size: 15px;
        line-height: 1.8;
    }

    .kg-card {
        background: linear-gradient(145deg, #20232A, #17191E);
        border: 1px solid #35312A;
        border-radius: 14px;
        padding: 19px;
        min-height: 105px;
    }

    .kg-card-label {
        color: #A6A19A;
        font-size: 11px;
        font-weight: 700;
        letter-spacing: 1.3px;
    }

    .kg-card-value {
        color: #D4AF65;
        font-size: 27px;
        font-weight: 800;
        margin-top: 12px;
    }

    .kg-note {
        background: #201D18;
        border: 1px solid #66512D;
        border-radius: 10px;
        padding: 14px 17px;
        color: #E4D5B8;
        font-size: 13px;
        line-height: 1.7;
        margin-bottom: 22px;
    }

    [data-testid="stMultiSelect"] [data-baseweb="tag"] {
        background: #594522 !important;
        border: 1px solid #D4AF65 !important;
        color: #F0D9A5 !important;
    }

    div[data-testid="stDownloadButton"] button {
        background: #D4AF65;
        color: #17130D;
        border: none;
        font-weight: 700;
        border-radius: 8px;
    }
    </style>
    """,
    unsafe_allow_html=True
)


# ============================================================
# 3. LOAD DATA
# ============================================================

@st.cache_data
def load_data(path):

    df = pd.read_csv(path)

    required_columns = [
        "Name",
        "Year",
        "Genre",
        "Rating",
        "Director",
        "Actor 1",
        "Actor 2",
        "Actor 3",
        "Primary_Genre",
        "Decade"
    ]

    missing = [
        column
        for column in required_columns
        if column not in df.columns
    ]

    if missing:
        raise ValueError(
            "Missing columns: " + ", ".join(missing)
        )

    for column in ["Year", "Rating", "Decade"]:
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

def clean_value(value):

    if pd.isna(value):
        return ""

    value = str(value).strip()

    if value.lower() in [
        "",
        "nan",
        "none",
        "unknown",
        "n/a",
        "not available"
    ]:
        return ""

    return " ".join(value.split())


def split_genres(value):

    if not isinstance(value, str):
        return []

    return [
        item.strip()
        for item in value.replace("/", ",").replace("|", ",").split(",")
        if item.strip()
    ]


def metric_card(label, value):

    st.markdown(
        f"""
        <div class="kg-card">
            <div class="kg-card-label">{label}</div>
            <div class="kg-card-value">{value}</div>
        </div>
        """,
        unsafe_allow_html=True
    )


# ============================================================
# 5. HERO SECTION
# ============================================================

st.html("""
<div class="kg-hero">
    <div class="kg-eyebrow">
        BHARATCINEMA DNA • MODULE 06
    </div>

    <div class="kg-title">
        Cinema Knowledge Graph
    </div>

    <div class="kg-subtitle">
        Discover the hidden connections across Indian cinema.
        Explore relationships between movies, actors, directors
        and genres through an interactive network.
    </div>
</div>
""")


st.markdown(
    """
    <div class="kg-note">
        <b>How it works:</b>
        Every node represents a movie, actor, director or genre.
        Connections represent relationships recorded in the
        dataset. The graph reflects available credits, not
        unverified personal or character relationships.
    </div>
    """,
    unsafe_allow_html=True
)


# ============================================================
# 6. SIDEBAR FILTERS
# ============================================================

st.sidebar.markdown("## 🕸️ KNOWLEDGE GRAPH")

st.sidebar.caption(
    "Explore connections in the Indian cinema dataset."
)

with st.sidebar.expander("Graph Settings", expanded=True):

    node_types = st.multiselect(
        "Select entity types",
        options=[
            "Movie",
            "Actor",
            "Director",
            "Genre"
        ],
        default=[
            "Movie",
            "Actor",
            "Director",
            "Genre"
        ]
    )

    max_movies = st.slider(
        "Maximum movies in graph",
        min_value=25,
        max_value=500,
        value=100,
        step=25
    )

    selected_decades = st.multiselect(
        "Filter by decade",
        options=sorted(
            movies["Decade"].dropna().unique().tolist()
        ),
        format_func=lambda value: f"{int(value)}s"
    )

    search_entity = st.text_input(
        "Search entity",
        placeholder="Actor, director, movie or genre"
    )


# ============================================================
# 7. FILTER MOVIES
# ============================================================

filtered_movies = movies.copy()

if selected_decades:

    filtered_movies = filtered_movies[
        filtered_movies["Decade"].isin(selected_decades)
    ]


if search_entity.strip():

    query = search_entity.strip()

    search_mask = pd.Series(
        False,
        index=filtered_movies.index
    )

    for column in [
        "Name",
        "Director",
        "Actor 1",
        "Actor 2",
        "Actor 3",
        "Genre",
        "Primary_Genre"
    ]:

        search_mask |= filtered_movies[column].str.contains(
            query,
            case=False,
            na=False,
            regex=False
        )

    filtered_movies = filtered_movies[search_mask]


# Prioritize search results and recent movies.
filtered_movies = filtered_movies.sort_values(
    "Year",
    ascending=False,
    na_position="last"
).head(max_movies)


# ============================================================
# 8. BUILD KNOWLEDGE GRAPH
# ============================================================

def build_graph(data, selected_types):

    graph = nx.Graph()

    for _, row in data.iterrows():

        movie_name = clean_value(row["Name"])

        if not movie_name:
            continue

        movie_id = f"MOVIE::{movie_name}::{row.name}"

        if "Movie" in selected_types:

            graph.add_node(
                movie_id,
                label=movie_name,
                category="Movie"
            )

        actors = []

        for column in ["Actor 1", "Actor 2", "Actor 3"]:

            actor = clean_value(row[column])

            if actor and actor not in actors:
                actors.append(actor)

        if "Actor" in selected_types:

            for actor in actors:

                actor_id = f"ACTOR::{actor}"

                graph.add_node(
                    actor_id,
                    label=actor,
                    category="Actor"
                )

                if "Movie" in selected_types:
                    graph.add_edge(
                        movie_id,
                        actor_id,
                        relation="Acted in"
                    )


        director = clean_value(row["Director"])

        if director and "Director" in selected_types:

            director_id = f"DIRECTOR::{director}"

            graph.add_node(
                director_id,
                label=director,
                category="Director"
            )

            if "Movie" in selected_types:
                graph.add_edge(
                    movie_id,
                    director_id,
                    relation="Directed"
                )


        genres = split_genres(row["Genre"])

        if not genres:
            primary_genre = clean_value(row["Primary_Genre"])
            if primary_genre:
                genres = [primary_genre]

        if "Genre" in selected_types:

            for genre in genres:

                genre_id = f"GENRE::{genre}"

                graph.add_node(
                    genre_id,
                    label=genre,
                    category="Genre"
                )

                if "Movie" in selected_types:
                    graph.add_edge(
                        movie_id,
                        genre_id,
                        relation="Belongs to genre"
                    )


    return graph


graph = build_graph(
    filtered_movies,
    node_types
)


# ============================================================
# 9. GRAPH METRICS
# ============================================================

total_nodes = graph.number_of_nodes()

total_edges = graph.number_of_edges()

total_components = (
    nx.number_connected_components(graph)
    if total_nodes
    else 0
)

density = nx.density(graph) if total_nodes > 1 else 0


# ============================================================
# 10. OVERVIEW
# ============================================================

st.subheader("Knowledge Graph Overview")

col1, col2, col3, col4 = st.columns(4)

with col1:
    metric_card("TOTAL NODES", f"{total_nodes:,}")

with col2:
    metric_card("CONNECTIONS", f"{total_edges:,}")

with col3:
    metric_card("NETWORK GROUPS", f"{total_components:,}")

with col4:
    metric_card("NETWORK DENSITY", f"{density:.4f}")


st.divider()


# ============================================================
# 11. ENTITY SUMMARY
# ============================================================

node_summary = pd.DataFrame([
    {
        "Entity": data["category"],
        "Name": data["label"],
        "Connections": graph.degree(node)
    }
    for node, data in graph.nodes(data=True)
])


if not node_summary.empty:

    entity_counts = (
        node_summary["Entity"]
        .value_counts()
        .to_dict()
    )

    col1, col2, col3, col4 = st.columns(4)

    for column, entity in zip(
        [col1, col2, col3, col4],
        ["Movie", "Actor", "Director", "Genre"]
    ):

        with column:

            metric_card(
                entity.upper(),
                f"{entity_counts.get(entity, 0):,}"
            )


# ============================================================
# 12. INTERACTIVE NETWORK GRAPH
# ============================================================

st.subheader("Interactive Cinema Network")

if total_nodes == 0:

    st.warning(
        "No graph nodes were created. Select at least one entity type."
    )

else:

    positions = nx.spring_layout(
        graph,
        seed=42,
        k=0.8,
        iterations=60
    )

    edge_x = []
    edge_y = []

    for source, target in graph.edges():

        x0, y0 = positions[source]
        x1, y1 = positions[target]

        edge_x.extend([x0, x1, None])
        edge_y.extend([y0, y1, None])


    edge_trace = go.Scatter(
        x=edge_x,
        y=edge_y,
        mode="lines",
        line=dict(
            width=0.8,
            color="#5B513E"
        ),
        hoverinfo="none"
    )


    category_colors = {
        "Movie": "#D4AF65",
        "Actor": "#55A6D9",
        "Director": "#B18AE0",
        "Genre": "#54B99A"
    }


    node_traces = []

    for category in [
        "Movie",
        "Actor",
        "Director",
        "Genre"
    ]:

        category_nodes = [
            node
            for node, data in graph.nodes(data=True)
            if data["category"] == category
        ]

        if not category_nodes:
            continue

        x_values = [
            positions[node][0]
            for node in category_nodes
        ]

        y_values = [
            positions[node][1]
            for node in category_nodes
        ]

        labels = [
            graph.nodes[node]["label"]
            for node in category_nodes
        ]

        degrees = [
            graph.degree(node)
            for node in category_nodes
        ]

        hover_text = [
            (
                f"<b>{graph.nodes[node]['label']}</b>"
                f"<br>Type: {category}"
                f"<br>Connections: {graph.degree(node)}"
            )
            for node in category_nodes
        ]

        node_traces.append(
            go.Scatter(
                x=x_values,
                y=y_values,
                mode="markers",
                name=category,
                text=hover_text,
                hoverinfo="text",
                customdata=[
                    graph.nodes[node]["label"]
                    for node in category_nodes
                ],
                marker=dict(
                    size=[
                        min(25, 9 + degree * 2)
                        for degree in degrees
                    ],
                    color=category_colors[category],
                    opacity=0.9,
                    line=dict(
                        width=1,
                        color="#FFFFFF"
                    )
                )
            )
        )


    fig = go.Figure(
        data=[edge_trace] + node_traces
    )

    fig.update_layout(
        title="Indian Cinema Relationship Network",
        height=750,
        paper_bgcolor=BG,
        plot_bgcolor=BG,
        font=dict(color=TEXT),
        hovermode="closest",
        showlegend=True,
        margin=dict(
            l=10,
            r=10,
            t=65,
            b=10
        ),
        legend=dict(
            bgcolor="rgba(0,0,0,0)",
            orientation="h",
            y=1.04
        ),
        xaxis=dict(
            showgrid=False,
            zeroline=False,
            showticklabels=False
        ),
        yaxis=dict(
            showgrid=False,
            zeroline=False,
            showticklabels=False
        )
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )


# ============================================================
# 13. MOST CONNECTED ENTITIES
# ============================================================

st.divider()

st.subheader("Most Connected Cinema Entities")

if not node_summary.empty:

    top_entities = node_summary.sort_values(
        "Connections",
        ascending=False
    ).head(15)

    fig = go.Figure(
        go.Bar(
            x=top_entities["Connections"],
            y=top_entities["Name"],
            orientation="h",
            marker=dict(
                color=top_entities["Connections"],
                colorscale=[
                    [0, "#594522"],
                    [1, "#D4AF65"]
                ]
            )
        )
    )

    fig.update_layout(
        title="Top 15 Entities by Number of Connections",
        height=500,
        paper_bgcolor=BG,
        plot_bgcolor=BG,
        font=dict(color=TEXT),
        yaxis=dict(
            autorange="reversed",
            gridcolor="#333333"
        ),
        xaxis=dict(
            gridcolor="#333333",
            title="Connections"
        ),
        margin=dict(
            l=20,
            r=20,
            t=60,
            b=30
        )
    )

    st.plotly_chart(
        fig,
        use_container_width=True
    )


# ============================================================
# 14. ENTITY EXPLORER
# ============================================================

st.divider()

st.subheader("Entity Explorer")

if not node_summary.empty:

    entity_type = st.selectbox(
        "Choose entity type",
        ["Movie", "Actor", "Director", "Genre"]
    )

    available_entities = sorted(
        node_summary.loc[
            node_summary["Entity"] == entity_type,
            "Name"
        ].unique().tolist(),
        key=str.casefold
    )

    if available_entities:

        selected_entity = st.selectbox(
            "Choose entity",
            available_entities,
            key="kg_entity_select"
        )

        matching_nodes = [
            node
            for node, data in graph.nodes(data=True)
            if (
                data["category"] == entity_type
                and data["label"] == selected_entity
            )
        ]

        if matching_nodes:

            selected_node = matching_nodes[0]

            neighbors = list(
                graph.neighbors(selected_node)
            )

            st.markdown(
                f"### Connections for {selected_entity}"
            )

            if neighbors:

                connection_records = []

                for neighbor in neighbors:

                    neighbor_data = graph.nodes[neighbor]

                    connection_records.append({

                        "Connected Entity": neighbor_data["label"],

                        "Entity Type": neighbor_data["category"],

                        "Relationship": graph.edges[
                            selected_node,
                            neighbor
                        ]["relation"]

                    })


                connection_df = pd.DataFrame(
                    connection_records
                )

                st.dataframe(
                    connection_df,
                    use_container_width=True,
                    hide_index=True
                )

                csv = connection_df.to_csv(
                    index=False
                ).encode("utf-8")

                st.download_button(
                    "Download Entity Connections",
                    data=csv,
                    file_name="entity_connections.csv",
                    mime="text/csv"
                )

            else:

                st.info(
                    "This entity has no connections in the current graph."
                )

    else:

        st.info(
            f"No {entity_type.lower()} entities available."
        )


# ============================================================
# 15. DOWNLOAD GRAPH DATA
# ============================================================

st.divider()

st.subheader("Export Knowledge Graph")

if not node_summary.empty:

    nodes_csv = node_summary.to_csv(
        index=False
    ).encode("utf-8")

    edges_df = pd.DataFrame([
        {
            "Source": graph.nodes[source]["label"],
            "Source Type": graph.nodes[source]["category"],
            "Target": graph.nodes[target]["label"],
            "Target Type": graph.nodes[target]["category"],
            "Relationship": data["relation"]
        }
        for source, target, data in graph.edges(data=True)
    ])

    edges_csv = edges_df.to_csv(
        index=False
    ).encode("utf-8")

    col1, col2 = st.columns(2)

    with col1:

        st.download_button(
            "Download Graph Nodes",
            data=nodes_csv,
            file_name="knowledge_graph_nodes.csv",
            mime="text/csv"
        )

    with col2:

        st.download_button(
            "Download Graph Relationships",
            data=edges_csv,
            file_name="knowledge_graph_relationships.csv",
            mime="text/csv"
        )


# ============================================================
# 16. FOOTER
# ============================================================

st.html("""
<div style="
    text-align:center;
    color:#85817A;
    font-size:11px;
    letter-spacing:1.5px;
    padding:30px 10px;
    border-top:1px solid #35312A;
    margin-top:40px;
">
    <span style="color:#D4AF65;">
        BHARATCINEMA DNA
    </span>
    <br><br>
    CINEMA KNOWLEDGE GRAPH • ENTITY RELATIONSHIPS
    <br><br>
    POWERED BY NETWORKX, PANDAS AND PLOTLY
</div>
""")
