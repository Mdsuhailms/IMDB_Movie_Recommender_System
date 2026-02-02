#---> IMPORT NECESSARY LIBRARIES <---

import streamlit as st
from movie_recommender import recommend_movies

#---> STREAMLIT UI CONFIGURATION. <---

st.set_page_config(page_title="IMDB Movie Recommender", layout="centered", initial_sidebar_state="collapsed")

#--------> CSS styling <--------
st.markdown("""
    <style>           
    /* IMDb title banner */
    .imdb-title {
        background-color: #f5d018;
        color: #000;
        padding: 2px 12px;
        border-radius: 8px;
        text-align: center;
        font-family: 'Arial Black', Arial, sans-serif;
        font-size: 32px;
        line-height: 1.0;
        margin-bottom: 10px;        
    }

    /* Intro container */
    .intro-box {
        background-color: #995200;
        padding: 2px 10px;
        border-radius: 10px;
        font-size: 20px;
        font-style: italic;
        color: #ffffff;
        margin-bottom: 20px;
    }

    /* Section headings */
    .section-label {
    font-size: 18px;
    font-weight: bold;
    color: #ffffff;
    margin-bottom: 1px;
    }
    
    /* Text area */
    textarea {
        background-color: #1c1c1c;
        color: white;
        border-radius: 10px;
        font-size: 16px;
        padding: 10px;
    }
    
    /* Buttons */
    .stButton>button,
    div[data-testid="stForm"] button{
        background-color: #f5c518;
        color: black;
        font-weight: bold;
        border-radius: 10px;
        padding: 10px 20px;
        border: none;
    }
            
    .stButton>button:hover,
    div[data-testid="stForm"] button:hover{
        background-color: #ffd84d;
    }
    
    /* Movie cards */
    .movie-card {
        background-color: #ffffff;
        color: black;
        border-radius: 15px;
        padding: 20px;
        margin-bottom: 20px;
        box-shadow: 5px 5px 8px rgba(255, 215, 0, 1);
    }
    
    /*Rating badge*/
    .rating{
        color: black;
        font-weight: bold;
        padding: 5px 10px;
        border-radius: 6px;
        display: inline-block;
        margin-bottom: 10px;
    }
    </style>
    """, unsafe_allow_html=True)

#---> UI TITLE. <---

st.markdown("""
        <div class= "imdb-title">
            <h1>🎥IMDB Movie Recommender🍿<h1>
        </div>
            
        <div class= "intro-box">
            Enter a brief description of the type of movie you're interested in 
            and we'll recommend some movies for you..!
        </div>
        """, unsafe_allow_html=True)

#---> GETTING USER INPUT FOR RECOMMENDATIONS. <---

with st.form("recommend_form"):

    st.markdown("""<div class= "section-label">
        ✍️ Enter Movie Storyline or theme:
        </div>
        """, unsafe_allow_html=True)
    
    user_input = st.text_area("",
                            height=150,
                            placeholder="e.g. family-friendly adventure, survival, thriller, political conflict..."
                            )
    submit = st.form_submit_button("Recommend Movies")

#---> ASSIGNING SESSION STATE FOR UI. <---

if "last_input" not in st.session_state:
    st.session_state.last_input = ""

if "results" not in st.session_state:
    st.session_state.results = None

if "visible_count" not in st.session_state:
    st.session_state.visible_count = 10

if st.session_state.last_input != user_input:
    st.session_state.results = None
    st.session_state.visible_count = 10
    st.session_state.last_input = user_input

#---> RECOMMENDING MOVIES PREFERENCE TO USER INPUT. <---

if submit:

    if user_input.strip() == "":
        st.warning("*Please enter a movie's storyline to get recommendations..*")
        st.session_state.results = None
        st.session_state.visible_count = 10

    else:
        st.session_state.results = recommend_movies(user_input)
        st.session_state.visible_count = 10

if st.session_state.results is not None and not st.session_state.results.empty:

    st.markdown("""<div class= "section-label">
            🔽 Sort Recommendations By:
            </div>
            """, unsafe_allow_html=True)

    sort_option = st.selectbox("",
                        options=["Relevance", "Highest Rated", "Lowest Rated"]
                        )       

    recommendations = st.session_state.results.copy()

    recommendations = recommendations[recommendations["similarity"] > 0.2]
    recommendations["movie_rating"] = recommendations["movie_rating"].astype(float)

    if sort_option == "Relevance":
        recommendations = recommendations.sort_values(by='similarity', ascending = False)
    elif sort_option == "Highest Rated":
        recommendations = recommendations.sort_values(by='movie_rating', ascending = False)
    elif sort_option == "Lowest Rated":
        recommendations = recommendations.sort_values(by='movie_rating', ascending=True)

    visible_movies = recommendations.iloc[:st.session_state.visible_count]

    st.subheader("🍿Recommended Movies:")

    for index, row in visible_movies.iterrows():
        st.markdown(f"""
        <div class="movie-card">
            <h3>{row['movie_name']}</h3>
            <div class="rating">⭐ {row['movie_rating']}</div>
            <p>{row['storyline']}</p>
        </div>
        """, unsafe_allow_html=True)
    
    if st.session_state.visible_count < len(recommendations):
        if st.button("Load 10 More"):
            st.session_state.visible_count += 10
