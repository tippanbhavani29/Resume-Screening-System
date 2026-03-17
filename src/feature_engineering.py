from sklearn.feature_extraction.text import TfidfVectorizer

def create_tfidf(corpus):
    vectorizer = TfidfVectorizer(max_features=3000)
    vectors = vectorizer.fit_transform(corpus)
    return vectorizer, vectors