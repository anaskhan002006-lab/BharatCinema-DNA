# 🎬 BharatCinema DNA
### An Indian Cinema Intelligence Platform | Python • Streamlit • Data Science • AI

**BharatCinema DNA** is an interactive Indian cinema intelligence platform that explores the Indian film ecosystem through data analytics, machine learning, network analysis, and generative AI.

Built with Python and Streamlit, the platform brings together cinema exploration, director analytics, regional cinema insights, movie recommendations, knowledge graphs, and an AI-powered cinema assistant in one application.

---

## ✨ Key Features

The platform currently includes eight modules:

### 1. 🎞️ Cinema DNA Explorer
Explore Indian cinema data and discover patterns across films, genres, directors, actors, and decades.

### 2. 📈 Cinema Trends
Analyze cinema trends across different decades using interactive data visualizations.

### 3. 🎬 Director Analyzer
Explore directors, their filmographies, associated genres, and patterns in their filmmaking records.

### 4. 🌏 Regional Cinema
Explore the diversity of Indian cinema through available regional and film-industry metadata.

### 5. 🎭 Character Intelligence
Explore actor filmographies, collaborations, and related cinema information. This module uses actor and film metadata rather than character-level dialogue or personality data.

### 6. 🕸️ Cinema Knowledge Graph
Visualize relationships between movies, actors, directors, and genres using graph-based network analysis.

### 7. 🤖 Movie Recommendation Engine
Discover similar movies using content-based filtering, TF-IDF vectorization, and cosine similarity.

### 8. 💬 Ask BharatCinema
Interact with an AI-powered Indian cinema assistant using Google's Gemini API. Ask questions and explore relevant information from the available movie dataset.

---

## 🖥️ Interface & Design

- Premium dark-themed interface.
- Gold-accented visual design.
- Interactive navigation and dashboards.
- Data-driven charts and visualizations.
- Movie exploration and recommendation interfaces.
- AI-powered conversational experience.

## 🛠️ Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming language |
| Streamlit | Interactive web application |
| Pandas | Data processing and analysis |
| NumPy | Numerical computing |
| Plotly | Interactive visualizations |
| Scikit-learn | TF-IDF and similarity calculations |
| NetworkX | Knowledge graph construction |
| SQLite | Database storage |
| Google Gemini API | AI-powered cinema assistant |
| HTML & CSS | Interface customization |
| Git & GitHub | Version control |

---

## 📊 Dataset

The project uses a cleaned Indian movies dataset containing approximately **15,497 movie records** and 12 columns.

Available fields include:

- Movie name
- Release year
- Duration
- Genre
- Rating
- Votes
- Director
- Lead actors
- Decade
- Primary genre

**Data considerations:** Some fields contain missing values. Analytics and recommendations depend on the information available in the dataset. The dataset does not provide verified character names, dialogue transcripts, or complete regional-language metadata.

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

Install the Gemini SDK if it is not already included:

```bash
pip install google-genai
```

### 6. Configure the Gemini API key

Create a file named `.streamlit/secrets.toml`:

```toml
GEMINI_API_KEY = "YOUR_GEMINI_API_KEY"
```

Replace the placeholder with your own API key.

**Security:** Never upload your API key or `secrets.toml` to GitHub.

### 7. Run the application

```bash
streamlit run app.py
```

The application will open in your default browser.

---

## 📸 Application Screenshots

The repository includes interface screenshots in the `screenshot/` directory.

### Dashboard

![BharatCinema Dashboard](screenshot/Dashboard.png)

### Cinema Filters

![Cinema Filters](screenshot/Cinema%20filters.png)

### Data Explorer

![Data Explorer](screenshot/Data%20Explorer.png)

### Director Intelligence

![Director Intelligence](screenshot/Director%20intelligence.png)

### Genre Intelligence

![Genre Intelligence](screenshot/Genre%20Intelligence.png)

---

## 🔮 Future Improvements

- Expanded and verified Indian cinema datasets.
- More advanced regional cinema analytics.
- Improved recommendation techniques.
- Enhanced AI-powered cinema question answering.
- Additional data visualizations and discovery features.

---

## 🎯 Project Objective

The objective of BharatCinema DNA is to make Indian cinema more discoverable and measurable by combining data science, machine learning, network analysis, and generative AI.

---

## 👨‍💻 Developer

**Anas Khan**  
Artificial Intelligence & Data Science Student

GitHub: [@anaskhan002006-lab](https://github.com/anaskhan002006-lab)

Project Repository: [BharatCinema-DNA](https://github.com/anaskhan002006-lab/BharatCinema-DNA)

---

## 📜 License

This project is developed for educational, learning, and portfolio purposes.
