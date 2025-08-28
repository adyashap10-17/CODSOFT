import pandas as pd
from sklearn.feature_extraction.text import CountVectorizer
from sklearn.metrics.pairwise import cosine_similarity


data = {
    'title': ['Gravity', 'The Dark Knight Rises', 'Interstellar', 'Zodiac', 'Vannila Sky'],
    'tags': [
        'sci-fi mind-bending dream thriller',
        'action crime superhero batman joker',
        'space time sci-fi future planets',
        'magician mystery trick suspense',
        'memory loss crime psychological mystery'
    ]
}

df = pd.DataFrame(data)


cv = CountVectorizer(max_features=5000, stop_words='english')
vectors = cv.fit_transform(df['tags']).toarray()
similarity = cosine_similarity(vectors)
def recommend(movie):
    movie = movie.lower()
    if movie not in df['title'].str.lower().values:
        return "Movie not found."

    index = df[df['title'].str.lower() == movie].index[0]
    distances = list(enumerate(similarity[index]))
    distances = sorted(distances, key=lambda x: x[1], reverse=True)[1:6]

    print(f"Top 5 recommendations for '{movie.title()}':")
    for i in distances:
        print(df.iloc[i[0]].title)

# Example
recommend("Zodiac")
recommend("Vannila Sky")