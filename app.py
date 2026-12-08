
import runpy
import textwrap
from pathlib import Path

import streamlit as st


# =========================================================
# 1. PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="BharatCinema DNA",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="expanded"
)

ROOT = Path(__file__).resolve().parent
PAGES_DIR = ROOT / "pages"


# =========================================================
# 2. HTML RENDERER
# =========================================================

def render_html(content):
    content = textwrap.dedent(content).strip()
    st.html(content)


# =========================================================
# 3. DESIGN SYSTEM
# =========================================================

render_html("""
<style>

@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&family=Playfair+Display:wght@500;600;700&display=swap');

:root {
    --bg: #090B10;
    --surface: #141923;
    --surface2: #1B2230;
    --gold: #D9B477;
    --gold-light: #F0D5A2;
    --white: #F4F0E8;
    --muted: #A0A7B5;
    --border: #2B3342;
}

.stApp {
    background: var(--bg);
    color: var(--white);
    font-family: 'DM Sans', sans-serif;
}

[data-testid="stAppViewContainer"] {
    background: var(--bg);
}

[data-testid="stHeader"] {
    background: rgba(9, 11, 16, 0.96);
}

.block-container {
    max-width: 1500px;
    padding-top: 2rem;
    padding-bottom: 3rem;
}

/* SIDEBAR */

[data-testid="stSidebar"] {
    background: #10141D;
    border-right: 1px solid #252C38;
}

[data-testid="stSidebar"] > div:first-child {
    padding-top: 2rem;
}

.brand {
    font-size: 25px;
    font-weight: 800;
    color: var(--gold-light);
    letter-spacing: -1px;
}

.brand-subtitle {
    color: #8992A1;
    font-size: 10px;
    letter-spacing: 2.5px;
    margin-top: 7px;
}

.sidebar-label {
    color: #858D9D;
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 2px;
    margin-top: 35px;
    margin-bottom: 15px;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label {
    padding: 9px 12px;
    border-radius: 9px;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
    background: #202838;
}

[data-testid="stSidebar"] p {
    color: #D8DCE5;
}

/* HERO */

.hero {
    min-height: 390px;
    padding: 48px;
    display: flex;
    flex-direction: column;
    justify-content: center;
    border-radius: 22px;
    overflow: hidden;
    background:
        linear-gradient(
            90deg,
            rgba(8, 10, 16, 0.97) 0%,
            rgba(8, 10, 16, 0.88) 55%,
            rgba(8, 10, 16, 0.35) 100%
        ),
        linear-gradient(135deg, #302116, #151B2A);
    border: 1px solid #5A4931;
    box-shadow: 0 20px 65px rgba(0,0,0,0.3);
}

.hero-label {
    color: var(--gold);
    font-size: 11px;
    font-weight: 700;
    letter-spacing: 3px;
    margin-bottom: 23px;
}

.hero h1 {
    font-family: 'Playfair Display', serif;
    font-size: clamp(38px, 5vw, 66px);
    line-height: 1.15;
    font-weight: 700;
    color: #FFF9EF;
    margin: 0;
}

.hero h1 span {
    color: var(--gold-light);
}

.hero-description {
    color: #C1C4CC;
    font-size: 15px;
    line-height: 1.9;
    max-width: 640px;
    margin-top: 20px;
}

.hero-note {
    color: var(--gold);
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 2px;
    margin-top: 27px;
}

/* SECTION HEADINGS */

.section-heading {
    color: #F4F0E8;
    font-size: 25px;
    font-weight: 750;
    margin-top: 42px;
    margin-bottom: 7px;
}

.section-description {
    color: #929BAA;
    font-size: 13px;
    margin-bottom: 22px;
}

/* METRICS */

.metric-card {
    background: linear-gradient(145deg, #1B2230, #121720);
    border: 1px solid var(--border);
    border-radius: 15px;
    padding: 23px;
    min-height: 130px;
}

.metric-label {
    color: #929BAA;
    font-size: 10px;
    letter-spacing: 1.8px;
    font-weight: 700;
}

.metric-value {
    color: var(--gold-light);
    font-size: 26px;
    font-weight: 750;
    margin-top: 14px;
}

.metric-note {
    color: #858E9D;
    font-size: 11px;
    margin-top: 5px;
}

/* FEATURE CARDS */

.feature-card {
    background: linear-gradient(145deg, #19202B, #121720);
    border: 1px solid #2A3240;
    border-radius: 16px;
    padding: 25px;
    min-height: 185px;
    transition: all 0.25s ease;
}

.feature-card:hover {
    border-color: var(--gold);
    transform: translateY(-4px);
}

.feature-icon {
    font-size: 29px;
    margin-bottom: 17px;
}

.feature-title {
    color: var(--gold-light);
    font-size: 17px;
    font-weight: 700;
    margin-bottom: 10px;
}

.feature-description {
    color: #A9B0BD;
    font-size: 13px;
    line-height: 1.8;
}

/* SPOTLIGHT */

.spotlight {
    background: linear-gradient(120deg, #282218, #171D28);
    border: 1px solid #59472E;
    border-radius: 17px;
    padding: 30px;
    margin-top: 35px;
}

.spotlight-label {
    color: var(--gold);
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 2px;
}

.spotlight-title {
    color: #F4F0E8;
    font-family: 'Playfair Display', serif;
    font-size: 27px;
    font-weight: 700;
    margin-top: 13px;
}

.spotlight-text {
    color: #B9BFC9;
    font-size: 14px;
    line-height: 1.9;
    margin-top: 12px;
}

/* MODULE HERO */

.module-hero {
    padding: 38px;
    border-radius: 20px;
    background: linear-gradient(120deg, #201D19, #141B28);
    border: 1px solid #51432E;
    margin-bottom: 30px;
}

.module-icon {
    font-size: 35px;
    margin-bottom: 15px;
}

.module-title {
    color: var(--gold-light);
    font-family: 'Playfair Display', serif;
    font-size: 37px;
    font-weight: 700;
}

.module-description {
    color: #B8BFCA;
    font-size: 14px;
    margin-top: 12px;
    line-height: 1.8;
}

/* CONTROLS */

.stButton > button,
.stDownloadButton > button {
    background: var(--gold);
    color: #15120D !important;
    border: none;
    border-radius: 9px;
    font-weight: 700;
}

.stButton > button:hover,
.stDownloadButton > button:hover {
    background: var(--gold-light);
    color: #15120D !important;
    border: none;
}

.stSelectbox label,
.stTextInput label,
.stMultiSelect label,
.stSlider label {
    color: #D9DCE4 !important;
}

.stSelectbox div[data-baseweb="select"] > div {
    background: #171D28;
    border-color: #30394A;
}

hr {
    border-color: #29313E !important;
}

/* FOOTER */

.footer {
    text-align: center;
    color: #7F8795;
    font-size: 10px;
    letter-spacing: 1.5px;
    padding: 30px 10px;
    border-top: 1px solid #29313E;
    margin-top: 50px;
}

.footer span {
    color: var(--gold);
}

footer {
    visibility: hidden;
}

#MainMenu {
    visibility: hidden;
}

@media(max-width: 768px) {
    .hero {
        padding: 27px;
        min-height: 330px;
    }

    .module-title {
        font-size: 28px;
    }

    .block-container {
        padding-left: 1rem;
        padding-right: 1rem;
    }
}

</style>
""")


# =========================================================
# 4. REUSABLE COMPONENTS
# =========================================================

def section_title(title, description):
    render_html(f"""
    <div class="section-heading">{title}</div>
    <div class="section-description">{description}</div>
    """)


def metric_card(label, value, note):
    render_html(f"""
    <div class="metric-card">
        <div class="metric-label">{label}</div>
        <div class="metric-value">{value}</div>
        <div class="metric-note">{note}</div>
    </div>
    """)


def feature_card(icon, title, description):
    render_html(f"""
    <div class="feature-card">
        <div class="feature-icon">{icon}</div>
        <div class="feature-title">{title}</div>
        <div class="feature-description">{description}</div>
    </div>
    """)


# =========================================================
# 5. MODULE CONFIGURATION
# =========================================================

modules = {
    "Cinema DNA Explorer": {
        "icon": "🎞️",
        "title": "Cinema DNA Explorer",
        "description": "Explore Indian cinema history, genre evolution and storytelling patterns.",
        "features": [
            "Film discovery and exploration",
            "Genre evolution analysis",
            "Historical cinema comparisons",
            "Storytelling pattern discovery"
        ],
        "file": "cinema_evolution.py"
    },

    "Cinema Trends": {
        "icon": "📊",
        "title": "Cinema Trends Intelligence",
        "description": "Understand how Indian cinema changes across decades.",
        "features": [
            "Decade-wise genre trends",
            "Film release analysis",
            "Cinema trend discovery",
            "Historical comparisons"
        ],
        "file": "cinema_trends.py"
    },

    "Director Analyzer": {
        "icon": "🎥",
        "title": "Director Signature Analyzer",
        "description": "Explore creative patterns and filmmaking styles of Indian directors.",
        "features": [
            "Director filmography analysis",
            "Genre preference discovery",
            "Director comparisons",
            "Creative pattern exploration"
        ],
        "file": "director_analyzer.py"
    },

    "Regional Cinema": {
        "icon": "🌏",
        "title": "Regional Cinema Intelligence",
        "description": "Discover the diversity of India's regional film industries.",
        "features": [
            "Regional movie exploration",
            "Regional cinema comparisons",
            "Genre analysis",
            "Cinema evolution"
        ],
        "file": "regional_cinema.py"
    },

    "Character Intelligence": {
        "icon": "🧠",
        "title": "Character Intelligence",
        "description": "Explore actor filmographies, appearances and collaboration patterns.",
        "features": [
            "Actor filmography analysis",
            "Actor collaboration networks",
            "Film appearance exploration",
            "Cast relationship analysis"
        ],
        "file": "character_intelligence.py"
    },

    "Knowledge Graph": {
        "icon": "🔗",
        "title": "Cinema Knowledge Graph",
        "description": "Explore relationships connecting Indian movies, actors, directors and genres.",
        "features": [
            "Actor and director connections",
            "Movie relationship mapping",
            "Collaboration networks",
            "Interactive graph exploration"
        ],
        "file": "knowledge_graph.py"
    },

    "Movie Recommendation Engine": {
        "icon": "🎬",
        "title": "Movie Recommendation Engine",
        "description": "Discover movies similar to your favourites using machine learning.",
        "features": [
            "Content-based recommendations",
            "Movie similarity analysis",
            "Genre and cast matching",
            "Personalized movie discovery"
        ],
        "file": "movie_recommendation.py"
    },

    "Ask BharatCinema": {
        "icon": "🤖",
        "title": "Ask BharatCinema",
        "description": "Chat with an AI cinema assistant and explore insights from the Indian movie dataset.",
        "features": [
            "Natural-language cinema questions",
            "AI-powered dataset exploration",
            "Movie, actor and director insights",
            "Conversational cinema research"
        ],
        "file": "ask_bharatcinema.py"
    }
}


# =========================================================
# 6. SIDEBAR NAVIGATION
# =========================================================

with st.sidebar:

    render_html("""
    <div class="brand">🎬 BharatCinema</div>

    <div class="brand-subtitle">
        INDIAN CINEMA INTELLIGENCE
    </div>

    <div class="sidebar-label">
        EXPLORE PLATFORM
    </div>
    """)

    navigation_options = [
        "Home",
        "Cinema DNA Explorer",
        "Cinema Trends",
        "Director Analyzer",
        "Regional Cinema",
        "Character Intelligence",
        "Knowledge Graph",
        "Movie Recommendation Engine",
        "Ask BharatCinema"
    ]

    page = st.radio(
        "Navigation",
        navigation_options,
        label_visibility="collapsed",
        key="bharatcinema_navigation"
    )

    st.divider()

    render_html("""
    <div style="padding:12px 0;">

        <div style="
            color:#D9B477;
            font-size:10px;
            font-weight:700;
            letter-spacing:2px;">
            PROJECT STATUS
        </div>

        <p style="
            color:#A0A7B5;
            font-size:12px;
            line-height:1.7;">
            Building the intelligence behind
            India's cinematic universe.
        </p>

        <div style="
            color:#747D8D;
            font-size:10px;">
            VERSION 3.0.0
        </div>

    </div>
    """)


# =========================================================
# 7. HOMEPAGE
# =========================================================

if page == "Home":

    render_html("""
    <div class="hero">

        <div class="hero-label">
            THE FUTURE OF INDIAN CINEMA RESEARCH
        </div>

        <h1>
            Discover the DNA<br>
            of <span>Indian Cinema.</span>
        </h1>

        <div class="hero-description">
            Explore the evolution of storytelling,
            understand cinematic relationships and uncover
            hidden patterns across India's diverse film
            industries through artificial intelligence.
        </div>

        <div class="hero-note">
            ARTIFICIAL INTELLIGENCE
            &nbsp; • &nbsp; DATA SCIENCE
            &nbsp; • &nbsp; CINEMA
        </div>

    </div>
    """)

    section_title(
        "Cinema Intelligence",
        "A new perspective on the stories, people and creativity behind Indian cinema."
    )

    col1, col2, col3 = st.columns(3, gap="medium")

    with col1:
        metric_card(
            "RESEARCH FOCUS",
            "Indian Cinema",
            "Bollywood and regional cinema"
        )

    with col2:
        metric_card(
            "TECHNOLOGY",
            "AI + ML",
            "Machine learning and NLP"
        )

    with col3:
        metric_card(
            "INTELLIGENCE MODULES",
            "8 Modules",
            "Explore cinematic intelligence"
        )

    section_title(
        "Explore the Platform",
        "Discover the different dimensions of Indian cinema."
    )

    # ROW 1

    row1 = st.columns(3, gap="medium")

    with row1[0]:
        feature_card(
            "🎞️",
            "Cinema DNA Explorer",
            "Investigate film history, genre evolution and storytelling patterns."
        )

    with row1[1]:
        feature_card(
            "📊",
            "Cinema Trends",
            "Study changing genres, themes and cinematic trends."
        )

    with row1[2]:
        feature_card(
            "🎥",
            "Director Analyzer",
            "Investigate creative patterns and filmmaking styles."
        )

    # ROW 2

    row2 = st.columns(3, gap="medium")

    with row2[0]:
        feature_card(
            "🌏",
            "Regional Cinema",
            "Discover the diversity of India's regional film industries."
        )

    with row2[1]:
        feature_card(
            "🧠",
            "Character Intelligence",
            "Explore actor filmographies and collaboration patterns."
        )

    with row2[2]:
        feature_card(
            "🔗",
            "Knowledge Graph",
            "Uncover relationships between films, actors and directors."
        )

    # ROW 3

    row3 = st.columns(3, gap="medium")

    with row3[0]:
        feature_card(
            "🎬",
            "Movie Recommendation Engine",
            "Discover similar movies through machine learning."
        )

    with row3[1]:
        feature_card(
            "🤖",
            "Ask BharatCinema",
            "Explore Indian cinema through an AI-powered conversational assistant."
        )

    with row3[2]:
        feature_card(
            "✦",
            "Cinema Research Lab",
            "Bring data science and cinema research together."
        )

    render_html("""
    <div class="spotlight">

        <div class="spotlight-label">
            THE RESEARCH BEHIND THE STORIES
        </div>

        <div class="spotlight-title">
            Cinema is more than entertainment.
        </div>

        <div class="spotlight-text">
            Every film captures an era, every actor
            contributes to a cinematic journey, and every
            story carries patterns waiting to be discovered.

            BharatCinema DNA brings these dimensions
            together through data science, machine learning
            and artificial intelligence.
        </div>

    </div>
    """)


# =========================================================
# 8. MODULE ROUTING
# =========================================================

else:

    module = modules[page]
    page_file = module["file"]

    target = PAGES_DIR / page_file

    if target.exists():

        try:
            runpy.run_path(str(target))

        except Exception as error:
            st.error(f"Unable to load {page}.")
            st.exception(error)

    else:

        st.error(
            f"Module file not found: {target}"
        )

        st.info(
            "Check that the Python file exists inside your pages folder "
            "and that its filename matches the module configuration."
        )


# =========================================================
# 9. FOOTER
# =========================================================

render_html("""
<div class="footer">

    <span>BHARATCINEMA DNA</span>

    &nbsp; | &nbsp;

    DECODING INDIAN CINEMA THROUGH INTELLIGENCE

    <br><br>

    BUILT WITH PYTHON, DATA SCIENCE & ARTIFICIAL INTELLIGENCE

</div>
""")
