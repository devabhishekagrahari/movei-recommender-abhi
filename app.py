import streamlit as st
import pickle
import pandas as pd
import requests


# --- Load Data ---
with open('movies.pkl', 'rb') as f:
    movies_df = pickle.load(f)
with open('similarity.pkl', 'rb') as s:
    similarity = pickle.load(s)

def fetch_poster(movie_id):
    requests.get()



# --- Recommendation Function ---
def recommend(movie):
    # Handle cases where the movie title doesn’t exist
    if movie not in movies_df['title'].values:
        return ["Movie not found."]

    movie_index = movies_df[movies_df['title'] == movie].index[0]
    distances = similarity[movie_index]
    # Enumerate & sort based on similarity score
    movies_list = sorted(list(enumerate(distances)), key=lambda x: x[1], reverse=True)[1:6]
    recommendations = [movies_df.iloc[i[0]].title for i in movies_list]
    return recommendations



# --- Streamlit UI ---
st.title('🎬 Movie Recommender System')
# Dropdown for movie selection
option = st.selectbox('Select a movie', movies_df['title'].values)
# Show selected movie
# st.write(f"**You selected:** {option}")
# Recommend button
if st.button('Recommend'):
    recommendations = recommend(option)
    st.subheader("Recommended Movies:")
    for name in recommendations:
        st.write("•", name)
