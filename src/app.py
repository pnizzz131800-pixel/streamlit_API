import streamlit as st
import app_db

# ====================== Main Page Title ======================

st.title("Welcome To Projec API")

# ====================== Sidebar Menu =========================

option = st.sidebar.selectbox("Choice Your Option", ('Insert Movies', 'Insert Movie by API Id',
                                                     'Insert Movies by API Movie Name',
                                                    'Read All Movies', "Update Movies", 'Delete Movie'))

# ====================== Option Handlers ======================

if option == "Insert Movies":
    title = st.text_input("Enter Your Movie Name: ")
    year = st.number_input("Enter Your Movie Year: ")
    country = st.text_input("Enter Your Movie Country:")
    imdb_rating = st.text_input("Enter Your Imdb Rating:")
    if st.button("Save Movie:"):
        app_db.insert_record(title, year, country, imdb_rating)

elif option == "Insert Movie by API Id":
    movie_id = st.text_input("Enter Your Movie Id:")
    if st.button("Save Movie:"):
        result = app_db.insert_record_api_id(movie_id)

elif option == "Insert Movies by API Movie Name":
    movie_name = st.text_input("Enter Your Movie Name:")
    if st.button("Save Movie:"):
        app_db.insert_record_api_moviename(movie_name)

elif option == "Read All Movies":
    if st.buttn("Read All?"):
        result = app_db.read_all_record()
        st.write(result)

elif option == "Update Movies":
    movie_id = st.number_input("Enter Your Movie Id:")
    imdb_rating = st.number_input("Enter Your Imdb Rating:")
    if st.button("Update Movies:"):
        app_db.update_record_byid(movie_id, imdb_rating)

elif option == "Delete Movie":
    movie_id = st.number_input("Enter Your Movie Id:")
    if st.button("Delete Movie:"):
        app_db.delete_record_byid(movie_id)
