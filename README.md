# 🎬 BharatCinema DNA

### An Indian Cinema Intelligence Platform | Python • Streamlit • Machine Learning • Data Analytics • Generative AI

BharatCinema DNA is an interactive Indian Cinema Intelligence Platform designed to explore the Indian film ecosystem through data analytics, machine learning, network analysis, and generative AI.

Built using Python and Streamlit, the platform brings together eight interactive modules covering cinema exploration, industry trends, director analytics, regional cinema, actor intelligence, movie recommendations, knowledge graphs, and AI-powered question answering.

---

## ✨ Key Features

BharatCinema DNA currently includes **8 integrated modules**:

### 1. 🎞️ Cinema DNA Explorer
Explore Indian cinema records and discover patterns across movies, genres, directors, actors, and decades.

### 2. 📈 Cinema Trends
Analyze cinema trends across different decades through interactive charts and visualizations.

### 3. 🎬 Director Analyzer
Explore directors, their filmographies, associated genres, and filmmaking patterns.

### 4. 🌏 Regional Cinema
Explore Indian cinema through available regional and film-industry metadata.

### 5. 🎭 Character Intelligence
Analyze actor filmographies, collaborations, and related movie information using available actor and film metadata.

*Note: This module does not perform fictional character-level analysis because verified character names and dialogue data are not available in the current dataset.*

### 6. 🕸️ Cinema Knowledge Graph
Visualize relationships between movies, actors, directors, and genres through graph-based network analysis.

### 7. 🤖 Movie Recommendation Engine
Discover similar movies using content-based filtering, TF-IDF vectorization, and cosine similarity.

### 8. 💬 Ask BharatCinema
Interact with an AI-powered Indian cinema assistant using Google's Gemini API. Ask cinema-related questions and explore information grounded in the available movie dataset.

---

## 🖥️ Interface & Design

- Premium dark-themed user interface.
- Gold-accented visual design.
- Interactive navigation and dashboards.
- Data-driven charts and visualizations.
- Movie exploration and recommendation interfaces.
- Conversational AI assistant.
- Organized multi-module application structure.

---

## 📸 Application Screenshots

### Main Dashboard
![BharatCinema Dashboard](screenshot/Dashboard.png)

### Cinema Filters
![Cinema Filters](screenshot/Cinema%20filters.png)

### Data Explorer
![Data Explorer](screenshot/Data%20Explorer.png)

### Director Intelligence
![Director Intelligence](screenshot/Director%20Intelligence.png)

### Genre Intelligence
![Genre Intelligence](screenshot/Genre%20Intelligence.png)

---

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web application |
| Pandas | Data processing and analysis |
| NumPy | Numerical computing |
| Plotly | Interactive data visualizations |
| Scikit-learn | TF-IDF and similarity calculations |
| NetworkX | Knowledge graph construction |
| SQLite | Database storage |
| Google Gemini API | AI-powered cinema assistant |
| HTML & CSS | Interface customization |
| Git & GitHub | Version control |

---

## 📊 Dataset

The platform uses a cleaned Indian movies dataset containing approximately **15,497 movie records and 12 columns**.

### Available Features

- Movie Name
- Release Year
- Duration
- Genre
- Rating
- Votes
- Director
- Actor 1
- Actor 2
- Actor 3
- Decade
- Primary Genre

### Dataset Considerations

- Some columns contain missing values.
- Analytics depend on the availability and quality of the underlying records.
- Character names, dialogue transcripts, and complete regional-language metadata are not available in the base dataset.
- Regional and actor insights should be interpreted within the limits of the available metadata.

---

## 📁 Project Structure

```text
BharatCinema-DNA/
│
├── app.py
│
├── pages/
│   ├── cinema_evolution.py
│   ├── cinema_trends.py
│   ├── director_analyzer.py
│   ├── regional_cinema.py
│   ├── character_intelligence.py
│   ├── knowledge_graph.py
│   ├── movie_recommendation.py
│   └── ask_bharatcinema.py
│
├── modules/
│   ├── __init__.py
│   └── data_cleaner.py
│
├── database/
│   └── bharatcinema.db
│
├── data/
│   └── processed/
│       └── indian_movies_cleaned.csv
│
├── screenshot/
│   ├── Dashboard.png
│   ├── Cinema filters.png
│   ├── Data Explorer.png
│   ├── Director Intelligence.png
│   └── Genre Intelligence.png
│
├── utils/
│
├── .streamlit/
│   └── config.toml
│
├── requirements.txt
├── .gitignore
└── README.md
```

---

## 🚀 Installation & Setup

Follow these steps to run BharatCinema DNA locally.

### 1. Clone the repository

```bash
git clone https://github.com/anaskhan002006-lab/BharatCinema-DNA.git
```

### 2. Navigate to the project directory

```bash
cd BharatCinema-DNA
```

### 3. Create a virtual environment

```bash
python -m venv venv
```

### 4. Activate the virtual environment

**Windows PowerShell:**

```powershell
.\venv\Scripts\Activate.ps1
```

**Windows Command Prompt:**

```cmd
venv\Scripts\activate.bat
```

### 5. Install dependencies

```bash
pip install -r requirements.txt
```

Install the Gemini SDK:

```bash
pip install google-genai
```

### 6. Configure the Gemini API key

Create a file named:

`.streamlit/secrets.toml`

Add your Gemini API key:

```toml
GEMINI_API_KEY = "YOUR_GEMINI_API_KEY"
```

Replace the placeholder with your own API key.

**Security:** Never upload `secrets.toml`, API keys, or other private credentials to GitHub.

### 7. Run the application

```bash
streamlit run app.py
```

The application will start locally and open in your default browser.

---

## 🧠 Core Concepts Used

| Concept | Application |
|---|---|
| Data Cleaning | Preparing movie records for analysis |
| Exploratory Data Analysis | Discovering cinema patterns |
| Data Visualization | Presenting interactive insights |
| Content-Based Filtering | Finding similar movies |
| TF-IDF Vectorization | Representing movie metadata |
| Cosine Similarity | Calculating movie similarity |
| Network Analysis | Exploring cinema relationships |
| Generative AI | Conversational cinema question answering |

---

## 🔮 Future Improvements

- Expand the dataset with more verified Indian cinema records.
- Improve regional cinema metadata and analytics.
- Enhance movie recommendation techniques.
- Improve AI-powered cinema question answering.
- Introduce additional data visualizations and discovery tools.
- Expand the platform with richer cinema intelligence features.

---

## 🎯 Project Objective

The objective of BharatCinema DNA is to make Indian cinema more discoverable and measurable by combining data science, machine learning, network analysis, and generative AI into a unified interactive platform.

The project demonstrates how data-driven technologies can be applied to explore the diversity, evolution, and relationships within the Indian film ecosystem.

---

## 👨‍💻 Developer

**Anas Khan**  
Artificial Intelligence & Data Science Student

- GitHub: [@anaskhan002006-lab](https://github.com/anaskhan002006-lab)
- Project Repository: [BharatCinema-DNA](https://github.com/anaskhan002006-lab/BharatCinema-DNA)

---

## 📜 License

This project is developed for educational, learning, and portfolio purposes.

No separate open-source license has currently been specified. Please contact the repository owner for permission before redistributing or reusing the project.
