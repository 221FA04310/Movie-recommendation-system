import streamlit as st
import pickle
import requests
import pandas as pd  # Ensure pandas is imported

# Load the movies and similarity data
movies = pickle.load(open("movies_list.pk1", 'rb'))
similarity = pickle.load(open("similarity.pk1", 'rb'))

# Extract the list of movie titles
movies_list = movies["title"].values

# Set up the Streamlit app
st.header("Movie Recommendation System")
selected_movie = st.selectbox("Select a movie: ", movies_list)

# Function to recommend movies
def recommend(movie):
    index = movies[movies["title"] == movie].index[0]
    distances = sorted(list(enumerate(similarity[index])), reverse=True, key=lambda vector: vector[1])
    recommend_movie = []
    recommend_poster = []
    for i in distances[1:6]:  # Get top 5 recommendations
        movie_id = movies.iloc[i[0]].id
        recommend_movie.append(movies.iloc[i[0]].title)
    return recommend_movie

# Display the recommendations when the button is clicked
if st.button("Show Recommendation"):
    movie_names = recommend(selected_movie)
    
    col1, col2, col3, col4, col5 = st.columns(5)
    
    with col1:
        st.text(movie_names[0])
        
    with col2:
        st.text(movie_names[1])

        
    with col3:
        st.text(movie_names[2])

        
    with col4:
        st.text(movie_names[3])

        
    with col5:
        st.text(movie_names[4])


