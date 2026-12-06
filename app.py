
import streamlit as st
import textwrap

# =========================================================
# 1. PAGE CONFIGURATION
# =========================================================

st.set_page_config(
    page_title="BharatCinema DNA",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="expanded"
)


# =========================================================
# 2. HTML RENDERER - IMPORTANT FIX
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

/* STREAMLIT CONTROLS */

.stButton > button {
    background: var(--gold);
    color: #15120D !important;
    border: none;
    border-radius: 9px;
    font-weight: 700;
}

.stButton > button:hover {
    background: var(--gold-light);
    color: #15120D !important;
    border: none;
}

.stSelectbox label,
.stTextInput label {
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
# 4. SIDEBAR NAVIGATION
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

    page = st.radio(
        "Navigation",
        [
            "Home",
            "Cinema DNA Explorer",
            "Character Intelligence",
            "Regional Cinema",
            "Director Analyzer",
            "Cinema Trends",
            "Knowledge Graph"
        ],
        label_visibility="collapsed"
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
            VERSION 2.0.0
        </div>

    </div>
    """)


# =========================================================
# 5. REUSABLE COMPONENTS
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

        <div class="feature-description">
            {description}
        </div>

    </div>
    """)


# =========================================================
# 6. HOMEPAGE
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
            understand fictional characters and uncover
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
            "Bollywood and regional industries"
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
            "6 Modules",
            "Explore cinematic intelligence"
        )

    section_title(
        "Explore the Platform",
        "Discover the different dimensions of Indian cinema."
    )

    row1 = st.columns(3, gap="medium")

    with row1[0]:
        feature_card(
            "🎞️",
            "Cinema DNA Explorer",
            "Investigate film history, genre evolution and storytelling patterns."
        )

    with row1[1]:
        feature_card(
            "🧠",
            "Character Intelligence",
            "Explore fictional character personalities, behaviours and relationships."
        )

    with row1[2]:
        feature_card(
            "🌏",
            "Regional Cinema",
            "Discover the diversity and evolution of India's regional film industries."
        )

    row2 = st.columns(3, gap="medium")

    with row2[0]:
        feature_card(
            "🎥",
            "Director Analyzer",
            "Investigate creative patterns and filmmaking styles."
        )

    with row2[1]:
        feature_card(
            "📊",
            "Cinema Trends",
            "Study changing genres, themes and cinematic trends."
        )

    with row2[2]:
        feature_card(
            "🔗",
            "Knowledge Graph",
            "Uncover relationships between films, actors and directors."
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
            Every film captures an era, every character
            represents a perspective, and every story
            carries patterns waiting to be discovered.

            BharatCinema DNA brings these dimensions
            together through data science and artificial
            intelligence.
        </div>

    </div>
    """)


# =========================================================
# 7. MODULE PAGES
# =========================================================

else:

    modules = {

        "Cinema DNA Explorer": {
            "icon": "🎞️",
            "title": "Cinema DNA Explorer",
            "description": "Explore Indian cinema history, genre evolution and storytelling patterns.",
            "features": [
                "Film discovery by decade and language",
                "Genre evolution analysis",
                "Historical cinema comparisons",
                "Storytelling theme discovery"
            ]
        },

        "Character Intelligence": {
            "icon": "🧠",
            "title": "Character Intelligence",
            "description": "Investigate fictional characters, personality traits and relationships.",
            "features": [
                "Character identification",
                "Dialogue-based personality analysis",
                "Character relationship mapping",
                "Character evolution analysis"
            ]
        },

        "Regional Cinema": {
            "icon": "🌏",
            "title": "Regional Cinema Intelligence",
            "description": "Discover the diversity of India's regional film industries.",
            "features": [
                "Hindi, Marathi, Tamil, Telugu and Malayalam cinema",
                "Language-wise industry comparisons",
                "Regional genre analysis",
                "Regional film exploration"
            ]
        },

        "Director Analyzer": {
            "icon": "🎥",
            "title": "Director Signature Analyzer",
            "description": "Explore creative patterns and storytelling styles of Indian filmmakers.",
            "features": [
                "Director filmography analysis",
                "Genre preference discovery",
                "Storytelling style analysis",
                "Director similarity analysis"
            ]
        },

        "Cinema Trends": {
            "icon": "📊",
            "title": "Cinema Trends Intelligence",
            "description": "Understand how Indian cinema changes across decades.",
            "features": [
                "Decade-wise genre trends",
                "Film release analysis",
                "Theme evolution",
                "Machine learning-based trend discovery"
            ]
        },

        "Knowledge Graph": {
            "icon": "🔗",
            "title": "Cinema Knowledge Graph",
            "description": "Explore relationships connecting Indian cinema.",
            "features": [
                "Actor and director connections",
                "Film and character relationships",
                "Collaboration networks",
                "Interactive graph exploration"
            ]
        }
    }

    module = modules[page]

    render_html(f"""
    <div class="module-hero">

        <div class="module-icon">
            {module["icon"]}
        </div>

        <div class="module-title">
            {module["title"]}
        </div>

        <div class="module-description">
            {module["description"]}
        </div>

    </div>
    """)

    section_title(
        "Module Capabilities",
        "Explore the capabilities planned for this intelligence module."
    )

    for i in range(0, len(module["features"]), 2):

        columns = st.columns(2, gap="medium")

        for j, column in enumerate(columns):

            index = i + j

            if index < len(module["features"]):

                with column:

                    feature_card(
                        "✦",
                        f"Capability {index + 1}",
                        module["features"][index]
                    )

    st.info(
        "This module is under development. "
        "Real Indian cinema data and AI-powered functionality "
        "will be integrated in upcoming development stages."
    )


# =========================================================
# 8. FOOTER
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
