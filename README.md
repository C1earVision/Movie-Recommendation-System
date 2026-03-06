# 🎬 Movie Recommendation System

A **content-based movie recommendation system** built with Python and Flask. Enter any movie title and get five similar movie recommendations — complete with posters fetched from the OMDb API.

---

## ✨ Features

- **Content-Based Filtering** — Recommends movies based on metadata similarity (genres, keywords, cast, crew, and overview).
- **Precomputed Similarity Matrix** — Uses cosine similarity on vectorized tags for fast, real-time recommendations.
- **Movie Posters** — Fetches poster artwork via the [OMDb API](https://www.omdbapi.com/).
- **Simple Web Interface** — Clean Flask-powered UI to search and view recommendations.

---

## 📂 Project Structure

```
Movie Recommendation System/
├── app.py                                        # Flask web application
├── Movie Recommender System Data Analysis.ipynb  # Data analysis & model building notebook
├── similarity_scores.npy                         # Precomputed cosine similarity matrix
├── data/
│   ├── tmdb_5000_movies.csv                      # TMDB 5000 movies dataset
│   ├── tmdb_5000_credits.csv                     # TMDB 5000 credits dataset
│   └── final.csv                                 # Processed dataset used by the app
└── templates/
    └── index.html                                # Frontend template
```

---

## 🛠️ Tech Stack

| Layer        | Technology                        |
| ------------ | --------------------------------- |
| Language     | Python 3                          |
| Framework    | Flask                             |
| Data Science | Pandas, NumPy, Scikit-learn       |
| Dataset      | TMDB 5000 Movies & Credits        |
| API          | OMDb API (movie posters)          |
| Frontend     | HTML, CSS (Jinja2 templates)      |

---

## 🚀 Getting Started

### Prerequisites

- Python 3.8+
- An [OMDb API key](https://www.omdbapi.com/apikey.aspx) (a free key is included for demo purposes)

### Installation

1. **Clone the repository**
   ```bash
   git clone https://github.com/C1earVision/Movie-Recommendation-System.git
   cd Movie-Recommendation-System
   ```

2. **Install dependencies**
   ```bash
   pip install flask pandas numpy requests scikit-learn jupyter
   ```

3. **Generate the similarity scores** — Open and run the entire Jupyter notebook first. This processes the raw datasets and produces `data/final.csv` and `similarity_scores.npy`, which the app depends on.
   ```bash
   jupyter notebook "Movie Recommender System Data Analysis.ipynb"
   ```
   > **Note:** You must run all cells in the notebook before starting the app.

4. **Run the app**
   ```bash
   python app.py
   ```

5. **Open your browser** and go to `http://127.0.0.1:5000`

---

## 📖 How It Works

1. **Data Preprocessing** *(notebook)* — The TMDB movies and credits datasets are merged, cleaned, and reduced to key features: `genres`, `keywords`, `cast`, `crew`, and `overview`.
2. **Tag Generation** — These features are combined into a single `tags` column and vectorized using **Count Vectorizer**.
3. **Similarity Computation** — **Cosine similarity** is computed across all movie vectors, producing a 4,800 × 4,800 similarity matrix saved as `similarity_scores.npy`.
4. **Recommendation** — When a user searches for a movie, the app looks up its index, sorts by similarity score, and returns the top 5 most similar movies.
5. **Poster Fetching** — Each recommended movie's poster is retrieved from the OMDb API and displayed in the UI.

---

## 📸 Usage

1. Type a movie name (e.g., *Avatar*) into the search box.
2. Click **Fetch Poster & Recommendations**.
3. View the movie's poster and five recommended similar movies.

---

## 📊 Data Analysis

The Jupyter notebook (`Movie Recommender System Data Analysis.ipynb`) contains the full exploratory data analysis and model-building pipeline, including:

- Dataset loading and inspection
- Data cleaning and feature engineering
- Text vectorization
- Cosine similarity matrix generation
- Exporting processed data and similarity scores

---

## 📝 License

This project is open-source and available for educational purposes.

