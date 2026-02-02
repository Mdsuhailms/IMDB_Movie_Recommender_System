#---> IMPORT NECESSARY LIBRARIES. <---

import pandas as pd
import re
import nltk
from nltk.corpus import stopwords
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity

#---> LOAD CSV FILE. <---

df = pd.read_csv("imdb_movies_2024.csv")

#---> DOWNLOAD STOPWORDS FROM NATURAL LANGUAGE TOOLKIT. <---

nltk.download('stopwords')
stop_words = set(stopwords.words('english'))

#---> REMOVING STOP WORDS AND TOKENIZE STORYLINE COLUMN. <---

def clean_text(text):

    text = text.lower()
    text = re.sub(r'[^a-zA-Z]', ' ', text)
    words = text.split()
    words = [word for word in words if word not in stop_words]
    return ' '.join(words)

df['cleaned_storyline'] = df['storyline'].apply(clean_text)

#---> VECTORIZE AND FIT STORYLINE FOR RECOMMENDATON. <---

tfidf = TfidfVectorizer()
tfidf_matrix = tfidf.fit_transform(df['cleaned_storyline'])

#---> RECOMMENDATION OF MOVIES FOR USER INPUT USING COSINE SIMILARITY. <---

def recommend_movies(user_input):

    user_input_cleaned = clean_text(user_input)
    user_input_vector = tfidf.transform([user_input_cleaned])
    
    similarity = cosine_similarity(user_input_vector, tfidf_matrix).flatten()

    df_similarity = df.copy()
    df_similarity["similarity"] = similarity

    recommended_movies = df_similarity.sort_values(by="similarity", ascending = False)
    
    return recommended_movies[['movie_name', 'movie_rating', 'storyline', 'similarity']]