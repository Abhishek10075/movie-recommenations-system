import streamlit as st
import pickle
import pandas as pd
import requests


def fetch_poster(movie_id):
    # Corrected string formatting syntax
    response = requests.get(f'https://api.themoviedb.org/3/movie/{movie_id}?api_key=6c9d3ee3b7e1d64942318c698e472345')
    data = response.json()
    # Safely get the poster path and construct the full URL
    poster_path = data.get('poster_path')
    if poster_path:
        return "http://image.tmdb.org/t/p/w500/" + poster_path
    return ""  # Return empty string if poster path is missing


def recommend(movie):
    # Find the index of the movie
    movie_index = movies[movies['title'] == movie].index[0]

    # Get the similarity scores for that movie
    distances = similarity[movie_index]

    # Get the top 5 most similar movies (excluding the movie itself)
    movie_list = sorted(list(enumerate(distances)), reverse=True, key=lambda x: x[1])[1:6]

    recommended_movies = []
    recommended_movies_posters = []

    # Print the titles of the recommended movies
    for i in movie_list:
        # i[0] is the index of the recommended movie in the 'movies' DataFrame
        # Correctly fetching the movie_id from the DataFrame using the index i[0]
        movie_id = movies.iloc[i[0]].movie_id

        # Append movie name
        recommended_movies.append(movies.iloc[i[0]].title)

        # fetch poster from the API and append
        recommended_movies_posters.append(fetch_poster(movie_id))

    # Function must return both lists
    return recommended_movies, recommended_movies_posters


# 1. Correct the filename to 'movies_dict.pkl'
movies_dict = pickle.load(open('movies_dict.pkl', 'rb'))
movies = pd.DataFrame(movies_dict)

similarity = pickle.load(open('similarity.pkl', 'rb'))

st.title("Movie Recommender System")

# 2. Correct the line break and ensure it's a single line
selected_movie_name = st.selectbox(
    'Select a movie to get recommendations:',
    movies['title'].values
)

# -----------------
# BUTTON DECORATION: Use an emoji and set the button type to 'primary' for a colored highlight.
# The 'primary' type will make the button the main accent color (often blue, but depends on your theme).
if st.button('🍿 Show Recommendation', type="primary"):
    # -----------------

    # Corrected variable name: selected_movie_name instead of selected_movie
    recommended_movie_names, recommended_movie_posters = recommend(selected_movie_name)

    # Corrected deprecated st.beta_columns to st.columns
    col1, col2, col3, col4, col5 = st.columns(5)

    with col1:
        st.text(recommended_movie_names[0])
        st.image(recommended_movie_posters[0])
    with col2:
        st.text(recommended_movie_names[1])
        st.image(recommended_movie_posters[1])

    with col3:
        st.text(recommended_movie_names[2])
        st.image(recommended_movie_posters[2])
    with col4:
        st.text(recommended_movie_names[3])
        st.image(recommended_movie_posters[3])
    with col5:
        st.text(recommended_movie_names[4])
        st.image(recommended_movie_posters[4])
        