import streamlit as st
import pickle
import requests
import pandas as pd


def fetch_poster(movie_id):
    url=f"https://api.themoviedb.org/3/movie/{movie_id}?api_key=b04409876475aeb27bb3b65d81c6dc31&language=en-US".format(movie_id=movie_id)
    response=requests.get(url)
    data=response.json()
    poster_path=data['poster_path']
    full_path="http://image.tmdb.org/t/p/w500/"+ poster_path
    return full_path

def recommend(movie):
    index=movies[movies['title']==movie].index[0]
    distances=similarity[index]
    movies_list=sorted(list(enumerate(distances)),reverse=True,key=lambda x:x[1])[1:6]

    recommended_movies=[]
    recommended_movies_posters=[]
    for i in movies_list:
        movie_id=movies.iloc[i[0]].movie_id
        recommended_movies_posters.append(fetch_poster(movie_id))
        recommended_movies.append(movies.iloc[i[0]].title)
        print("Selected movie:",movie)
        print("Index found:",index)
        print("Movies list:",movies_list)
    return recommended_movies,recommended_movies_posters


st.header('Movie Recommender System')
movies=pickle.load(open('artificats/movie_list.pkl','rb'))
similarity=pickle.load(open('artificats/similarity.pkl','rb'))
movie_list=movies['title'].values
selected_movie=st.selectbox(
'Type or select a movie to get a recommendation',
 movie_list
)
if st.button('Show recommendation'):
    recommended_movies_name,recommended_movies_poster=recommend(selected_movie)
    col1,col2,col3,col4,col5=st.columns(5)
    with col1:
        st.text(recommended_movies_name[0])
        st.image(recommended_movies_poster[0])
    with col2:
        st.text(recommended_movies_name[1])
        st.image(recommended_movies_poster[1])
    with col3:
        st.text(recommended_movies_name[2])
        st.image(recommended_movies_poster[2])
    with col4:
        st.text(recommended_movies_name[3])
        st.image(recommended_movies_poster[3])
    with col5:
        st.text(recommended_movies_name[4])
        st.image(recommended_movies_poster[4])



#Dataset 
#https://tinyurl.com/msmkpv3n
#https://tinyurl.com/3sm9nw72