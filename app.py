from flask import Flask, render_template, request
import requests
import numpy as np
import pandas as pd

movies = pd.read_csv('./data/final.csv')
similarity = np.load('similarity_scores.npy')

app = Flask(__name__)

OMDB_API_KEY = "a81f245"

def fetch_poster(movie_title):
    url = f"http://www.omdbapi.com/?t={movie_title}&apikey={OMDB_API_KEY}"
    response = requests.get(url).json()
    return response.get("Poster", None)

def recommend(movie):
    try:
        index = movies[movies['title'] == movie].index[0]
        distances = sorted(list(enumerate(similarity[index])), reverse=True, key=lambda x: x[1])
        recommended_movies = []

        for i in distances[1:6]:
            movie_title = movies.iloc[i[0]].title
            poster_url = fetch_poster(movie_title)
            recommended_movies.append({"title": movie_title, "poster": poster_url})

        return recommended_movies
    except IndexError:
        return []  
    
@app.route("/", methods=["GET", "POST"])
def home():
    movie_poster = None
    error = None
    recommendations = []

    if request.method == "POST":
        movie_name = request.form.get("movie_name")
        if movie_name:
            # Fetch movie details from OMDb API
            url = f"http://www.omdbapi.com/?t={movie_name}&apikey={OMDB_API_KEY}"
            response = requests.get(url).json()

            if response.get("Response") == "True":
                movie_poster = response.get("Poster")
                # Fetch recommended movies and their posters
                recommendations = recommend(movie_name)
            else:
                error = response.get("Error", "Movie not found!")

    return render_template(
        "index.html", 
        movie_poster=movie_poster, 
        recommendations=recommendations, 
        error=error
    )

if __name__ == "__main__":
    app.run(debug=True)
